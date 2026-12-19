# Ties and products at a maximum

We use the actual involutions of $G$, together with
$$
 H_t=C_G(t),\quad U_t=O_{2'}(H_t),\quad X_t=H_t/U_t,\quad \pi_t:H_t\to X_t.
$$
Keep the B5 hypotheses from [A3](Assembly.md). In particular $G$ is nonabelian simple, and a component occurs in some $X_t$. Selection is by finite tests on the groups. The proof uses the single-edge calculation of [T08 P §2](../T08/01-ProjectedSelection.md), including [LocalTransfer §§1–4](../../HighRank/outer/LocalTransfer.md), and the group arguments of [T08 C](../T08/04-Singleton.md). The application at the end uses [T08 S](../T08/02-Separation.md) and the simple-group strongly closed conclusion of [T05](../T05/Reduction.md). The exact endpoints of those inputs matter.

## 1. A restricted rank maximum for an individual component

Put $m=\max_{t,M}|M/Z(M)|$ over the components of all $X_t$. Choose any occurring simple type $S$ of order $m$, and any cover type $M$ of greatest order over $S$ in this list. Suppose $s=r_2(M)\ge2$. For an occurrence $(t,M)$ write $Q=C_{X_t}(M)$, $R=\pi_t^{-1}Q$, $K=(\pi_t^{-1}M)^{(\infty)}$ and $d=r_2(Q)$. Here and below a terminal derived subgroup is indicated by the superscript $(\infty)$.

**M1.** In T08 P, parts 1, 2 and 4 hold on maximizing $d$ over **any** nonempty sublist containing all occurrences which have another disjoint component of this same cover type in their $X_t$. In particular one may maximize over multiple occurrences alone when there are any. If no two such components are ever disjoint, parts 1, 2 and 4 apply at every occurrence. Part 3 with its extra Sylow order optimization applies to a transported occurrence if it too belongs to the sublist.

*Proof.* On the edge from $t$ to an involution $b\in R$, the fixed restriction $D_b=C_K(b)^{(\infty)}$ maps in $X_b$ onto a single component of the same type or onto a diagonal on two components. In the second alternative the supporting components $L,L^{\pi_b(t)}$ are each isomorphic to $M$. Indeed either of them maps centrally onto the diagonal, with simple quotient $S$, and the order bound for the cover forces equality. Their intersection is trivial since a nontrivial intersection is central of $2$-power order and admits a common involution fixed by the interchanging automorphism. Such an involution would die under the diagonal map.

Thus every paired $b$ is tested against the maximum in M1. For $b$ in an elementary subgroup $F\le R$ of rank $d$, the kernel of the permutation on its two supporting factors has rank $d-1$ since $t\in F$. It centralizes both factors and misses the second one by interchange and disjointness. This gives a projected centralizer of rank at least $d-1+s>d$. For an arbitrary paired $b$ with $d\le s$ the rank is at least $1+s$, by adjoining the central $\pi_b(b)$ to a largest elementary subgroup in the second factor. These are exactly the two comparisons with the rank maximum in [P §4](../T08/01-ProjectedSelection.md). The passage to all $b$ when $d>s$ uses only the triangle at single involutions, a normal four in a Sylow subgroup of $R$ and the square argument in that section. None requires additional optimality at a transported occurrence. The edge, triangle and generation arguments now apply as written. The comparison for part 3 additionally bounds the $2$-part of a transported centralizer and therefore requires that occurrence in the sublist. $\square$

## 2. Maximize the number of components before comparing centralizers

Fix any nonempty set of occurring simple types of order $m$. Use all covers over these types, or restrict for each chosen type to one or more of its largest-order cover types. It suffices for the selection rule to have the following property. A supporting component of the same simple quotient type with a central epimorphism onto a selected cover is again selected. The property is required only among occurrences in the groups $X_t$.

Let $n(t)$ count the selected components of $X_t$. Put $k=\max_t n(t)$ and $\Delta=\{t:n(t)=k\}$. Thus $k\ge1$. For $t\in\Delta$ let $L_t$ be the product of **all** its selected components. Write
$$
 K_t=(\pi_t^{-1}L_t)^{(\infty)},\qquad
 Q_t=C_{X_t}(L_t),\qquad R_t=\pi_t^{-1}Q_t .
$$
All are normal in their respective ambient centralizers or quotients by invariance under conjugation. The components commute pairwise, possibly with central overlaps, and $L_t/Z(L_t)$ is the direct product of their simple central quotients. In particular $L_t$ is perfect and $Z(L_t)$ is a $2$-group. Indeed each component centre is an abelian subnormal subgroup of $X_t$, whose odd part lies in the trivial odd core. Modulo the product of these centres, a nontrivial overlap of one simple factor with the product of the others would centralize that factor. This proves the direct product assertion and identifies the centre. We never count a shared central involution twice in computing $r_2(Q_t)$.

**M2.** For $t\in\Delta$ and any involution $b\in R_t$ one has $b\in\Delta$, $t\in R_b$, and
$$
 C_{R_t}(b)=C_{R_b}(t),\qquad
 C_{K_t}(b)^{(\infty)}=C_{K_b}(t)^{(\infty)} .                 \tag{M}
$$
The common perfect subgroup identifies $L_t$ with $L_b$, with kernel its odd core on either projection. These identifications induce a bijection of the $k$ factors preserving their isomorphism types. In the common centralizer a $2$-element belongs to $K_t$ if and only if it belongs to $K_b$.

*Proof.* The assertion for $b=t$ is immediate. For $b\ne t$, write $M_1,\ldots,M_k$ for the factors at $t$ and $K_i^*=(\pi_t^{-1}M_i)^{(\infty)}$. Each $D_i=C_{K_i^*}(b)^{(\infty)}$ maps onto $M_i$ by the odd-fibre and perfectness argument in P §2. In the quotient of $H_t\cap H_b$ by its odd core these give $k$ distinct components. To see distinctness, project the common centralizer onto $C_{X_t}(\pi_t(b))$ with odd kernel. Its odd core maps onto the odd core there by the product order formula. The different $M_i$ have trivial odd core and survive as distinct components after this projection modulo odd cores, since their images commute and are nonabelian.

By LocalTransfer, support in $X_b$ of each such maximal simple quotient is a nonempty orbit of components under $\pi_b(t)$, with disjoint supports for distinct $i$. Each supporting component has a central epimorphism onto the corresponding image of $D_i$, hence is selected. Therefore
$$
 k\ \ge\ n(b)\ \ge\ \sum_{i=1}^k|\operatorname{supp}_{X_b}(D_i)|\ \ge\ k .
$$
All orbits are singletons, exhaust the selected components at $b$, and are fixed pointwise by $\pi_b(t)$. In a singleton the full supporting component is the image, so the single-edge equality of P §2 applies to each $D_i$, with the same kernel on projection to $X_t$ and $X_b$. In particular $t\in R_b$. Intersect the two equalities for the kernels of the common-centralizer action on the paired components over all $i$ to obtain the first equality of (M).

For the other equality put $D=\langle D_i:1\le i\le k\rangle$. The common centralizer permutes these subgroups, by the construction at $t$. Their join is perfect and projects onto $L_t$. It lies in $C_{K_t}(b)$, since derived series respect inclusions. The quotient of this fixed group by $D$ is odd, hence soluble by Part I. Consequently $D=C_{K_t}(b)^{(\infty)}$. Reversing the construction using the same individual restrictions at $b$ gives the other side. Each projection has odd kernel on $D$, and any normal odd subgroup maps trivially into either $L_t$ or $L_b$, so the kernels coincide. The odd indices just proved give the last assertion on $2$-elements. $\square$

Here the maximum is only a count of components at involutions. The odd kernels need not centralize the lifts. In particular the equality of restricted groups in (M) gives no equality of $K_t$ and $K_b$.

## 3. A four acting on a product

For distinct commuting $a,b\in\Delta$ call the pair matched if $b\in R_a$, and a crossing otherwise. By M2 the order does not matter. A crossing is large on the $a$ side if there is a four in $C_{R_a}(b)$.

**M3.** Suppose $r_2(Q_t)\ge2$ at every $t\in\Delta$. Under the indicated T08 and T05 inputs there is a large crossing, say at $a,b$, and a four $F\le C_{R_a}(b)$ through $a$ such that
$$
 F^\#\subseteq\Delta,\qquad F\le R_f,\qquad |R_f\cap R_b|\text{ is odd}
 \quad(f\in F^\#).
$$
In particular $F$ acts faithfully on $L_b$, and $b$ acts nontrivially on $L_f$ at each of the three points. The action on individual coordinates is sharpened in M4 below when all covers are selected.

*Proof.* The argument of [T08 C §§2–7](../T08/04-Singleton.md) has the following precise specialization. Replace its $M_i$ by $L_i$ and its canonical lifts and preimages by those in M2. We detail the checks for this change, including where one needs a property of the section rather than a property of a single factor.

1. The entire local comparison (C1) is (M), including membership of common $2$-elements. If an involution $c$ lay in $R_a\cap R_b$ at a crossing, then $a,b\in R_c$ by M2, and (M) at $a,c$ would give $b\in R_a$. Thus the intersection has odd order. Given the large crossing, one may take $F$ through $a$ by its centrality in $R_a$. Applying (M) at $a,f$ gives $F\le R_f$ and $b\notin R_f$. This proves the asserted actions.
2. Suppose there is no large crossing. For $i\in\Delta$, let $\Delta_i$ consist of the images of members of $\Delta\cap H_i$ in $X_i$. All involution lifts of each image belong to $\Delta$ by conjugacy over a group of order two. If such an image belongs to $L_i$, it centralizes $Q_i$ and the centralizer of a lift in $R_i$ maps onto $Q_i$ by parity on odd fibres. The rank hypothesis gives a four there, so the pair must be matched. This proves $\Delta_i\cap L_i\subseteq Z(L_i)$, exactly (C2). For a crossing, the fixed-coset argument (C3) in $R_i$ now gives the displacement by $i$. It uses the properness of the fixed subgroup in a stable Sylow subgroup, from $r_2(Q_i)\ge2$ and the absence of a four in the fixed group. Thus products of distinct commuting members stay in $\Delta$, and the corresponding statement holds in $\Delta_i$ by lifting a four. At a crossing $i,j$, the centralizer of $\bar j$ in $Q_i$ has the sole involution $\bar i$, using bars for images in $X_i$.
3. The use of [III.1](../../RankTwo/01-isolation.tex#L795) in C §4 requires $O(L_i)=1$, and after establishing $\bar i\in Z(L_i)$ it requires $O(L_i/\langle\bar i\rangle)=1$. Both follow since any normal odd subgroup has trivial image in every simple coordinate and the remaining centre is a $2$-group. The group $L_i$ is perfect, so nontrivial action on it remains nontrivial after division by a central subgroup. In $L_i\langle\bar j\rangle$ or its indicated quotient, centrality modulo the odd core would give trivial action by intersecting that core with the normal image of $L_i$. Thus III.1 applies twice. The first commuting conjugate gives $\bar i\in Z(L_i)$ by (C2) and the sole-involution assertion. The second gives $r\in L_i$ with $r^2=\bar i$, inverted by $\bar j$, such that $\bar j r$ is conjugate to $\bar j$.
4. The common-centralizer calculation (C5)–(C7) in C §5 uses normality of $R_h$ in $H_h$, odd intersections, the fixed lifts, and $[r,Q_i]=1$. Each holds here. In particular the three cyclic groups in that calculation are the images of $D\cap R_h$ in $D/O(D)$, where $D=C_G(\langle i,j\rangle)$. The root and second displacement argument of C §6 uses only (C7), $r\in L_i$, $L_i\cap Q_i=Z(L_i)$, product closure of $\Delta_i$, and the rank and unique fixed involution in the local Sylow calculation. If $r\in Z(L_i)$ then $r$ centralizes $Q_i$ and the cyclic normalizer contradiction there applies. Otherwise $r^{-1}d$ in that argument acts nontrivially on $L_i$ and belongs to $\Delta_i-Q_i$. Its quaternion normalizer contradiction applies unchanged. This excludes every crossing under the present supposition.
5. The central-point and fusion argument of C §7 uses product closure, conjugation invariance and (M). For $P\in{\rm Syl}_2(G)$ it gives $t\in Z(P)\cap\Delta$ and strongly closed subgroups $P\cap K_t$, $P\cap R_t$. They are nontrivial since both groups are normal in $H_t\ge P$ and have even order. Their intersection maps isomorphically to $Z(L_t)$ by lifting through $U_t$ and the odd index of $K_t$ in the preimage. By T08 S the intersection is nontrivial. Its subgroup $V$ of elements killed by two is consequently nontrivial, elementary abelian and strongly closed. T05 gives all involutions of $P$ in $V$, and either $P$ elementary or an ambient Suzuki or unitary root-group case. In the first case $P=V$, so the Sylow subgroup $\pi_t(P\cap K_t)$ of $L_t$ lies in $Z(L_t)$, impossible by the even order of every nonabelian simple coordinate from Part I. In the other cases the involution centralizer is soluble by the unique fixed point and soluble point stabilizer in [II.2](../../Embedding/02-models.tex#L709), contrary to its nontrivial perfect image subgroup $L_t$ in $X_t$. This contradiction finishes the proof. $\square$

## 4. Faithful actions on individual components

Now use **all covers** over the chosen simple types of order $m$. For every nonidentity elementary abelian $2$-group $E\le G$, let $h(E)$ be the number of components with these simple quotient types in $X_E=C_G(E)/O(C_G(E))$. In particular $h(\langle t\rangle)=n(t)$.

**Counting lemma.** For $1\ne i\in E$, let $E$ act in $X_i$ by conjugation. Then $h(E)$ equals the number of orbits on the selected components of $X_i$ for which the stabilizer of a component centralizes that component.

*Proof.* We have
$$
 X_E\simeq C_{X_i}(E)/O(C_{X_i}(E)).
$$
Indeed the projection of the common centralizer onto this fixed group is onto by parity on each odd fibre and has odd kernel. By LocalTransfer, each selected component in $X_E$ has support one orbit of components in $X_i$ with simple quotient order at least $m$, hence equal to $m$ and of the corresponding type. Its point stabilizer acts trivially. Distinct components have disjoint supports.

Conversely let $\mathcal O$ be an orbit with that stabilizer condition. Put $W=\prod_{M\in\mathcal O}M$. For a representative $M$ and a transversal of the point stabilizer in $E$, the map
$$
        x\longmapsto \prod_{g} x^g\quad (x\in M)
$$
is a homomorphism into $C_W(E)$, since different factors commute and the stabilizer acts trivially. Its image $D$ projects onto the full diagonal on the simple coordinates. The fixed subgroup of $W/Z(W)$ is exactly that diagonal, because one coordinate determines the others. Hence $C_W(E)=D C_{Z(W)}(E)$ and $D=C_W(E)'$. The group $D$ is quasisimple, a central quotient of $M$, with a $2$-group centre. It is subnormal in $C_{X_i}(E)$ by the chain through $C_W(E)$ and $C_{E(X_i)}(E)$, where $E(X_i)$ in the subscript denotes the layer. Its intersection with the odd core is therefore trivial by quasisimplicity and its centre. The image is still a component of the required simple type. Distinct orbits give commuting perfect images and so distinct components. In this step the centre may have decreased, which is why all covers are used. $\square$

**M4.** Let $a,b\in\Delta$ be a crossing, and let $F\le C_{R_a}(b)$ be elementary of rank at least two and contain $a$. Then $F$ preserves **each** selected component of $X_b$. On each one its action is either trivial or faithful. The faithful alternative occurs on at least one component. More precisely, the set of components acted on nontrivially is the same for every $f\in F^\#$, namely those on which $a$ acts nontrivially.

*Proof.* At each $f\in F^\#$ one has $F\le R_f$, by (M). Computing the lemma in $X_f$ gives
$$
             h(\langle b,f\rangle)=h(\langle b,F\rangle).       \tag{2}
$$
In fact the actions on all selected components in $X_f$ are the same after adjoining the rest of $F$. The orbit count uses no other components. Now compute both sides in $X_b$, where $b$ acts trivially. For each $F$-orbit of selected components, the contribution for $\langle f\rangle$ is at least that for $F$. If the stabilizer centralizes its factor, every subgroup orbit still has this property. If it does not, the original contribution is zero.

* An orbit of size at least four contributes strictly more for any $f$ if the stabilizer centralizes its factor. Otherwise choose $f$ moving a factor. A two-element orbit under $\langle f\rangle$ then contributes one.
* For an orbit of size two with centralizing stabilizer take a nonidentity $f$ in that stabilizer, possible since $r_2(F)\ge2$. This gives two contributions instead of one. With a noncentralizing stabilizer use an interchange as above.
* On a singleton, a nontrivial action with nontrivial kernel gives a strict increase for $f\ne1$ in the kernel.

All these strict increases contradict (2). This proves the assertion, including nonemptiness of the faithful set since $a\notin R_b$. For a perfect component the action on its simple quotient has the same kernel, by the central displacement homomorphism. $\square$

**M5.** At a large crossing let $Y=C_{R_a}(b)$ and $J$ be generated by all its involutions. Each involution of $Y$ preserves all the selected components at $b$ and acts nontrivially on precisely the same nonempty set of them. On each of those components $N$ the homomorphism
$$
                 J\longrightarrow\operatorname{Aut}(N/Z(N))
$$
has odd kernel. In particular $r_2(Y)\le r_2(\operatorname{Aut}(N/Z(N)))$. No such assertion is made about all of $R_a$.

*Proof.* Each involution of $Y$ other than $a$ forms a four with $a$ because $a$ is central in $R_a$. Apply M4 to each such four. The action of $J$ is defined as all its generators preserve each coordinate. No involution can lie in the indicated kernel, and every elementary subgroup of $Y$ belongs to $J$. $\square$

## 5. A four with actual lifts on one side

Use M4 for a four $F$ and call its nontrivially acted-on factors at $b$ the active factors **for this action**. This use of the adjective does not describe their action on an odd kernel. Suppose
$$
                      [K_f,U_f]=1\quad(f\in F^\#).             \tag{3}
$$
For even one active factor $N$ at $b$ assume
$$
                     N=\langle C_N(f): f\in F^\#\rangle .       \tag{4}
$$
In (4) the action is in $X_b$. It suffices to prove generation on the simple quotient by the **images** of these fixed subgroups, by perfectness and centrality of $Z(N)$.

**M6.** Under (3) and (4) the only active factor at $b$ is $N$, and $Z(N)=1$. More precisely put $B=(\pi_b^{-1}N)^{(\infty)}$. Then
$$
                 \pi_b(C_B(K_a))=N .
$$
If also $[B,U_b]=1$, then $[B,K_a]=1$. On the $k$ selected components at $a$ the action of $b$ fixes all but one pointwise and acts nontrivially on the remaining component, or fixes all but two pointwise and interchanges those two.

*Proof.* By (3), $R_f$ centralizes $K_f$. Indeed it normalizes $K_f$ and acts trivially modulo $K_f\cap U_f$, which is central there. Every resulting displacement is a homomorphism into this centre and so is trivial by perfectness. Thus (M) gives $K_a=K_f$ for each $f\in F^\#$.

The group $F$ normalizes $B$ by M4. For each $f$ the map $C_B(f)\to C_N(f)$ is onto by counting in each odd fibre. Also $C_B(f)\le H_f\le N_G(K_f)=N_G(K_a)$. Hence
$$
 W=B\cap N_G(K_a)
$$
maps onto $N$ by (4). The subgroup $C_B(K_a)$ is normal in $W$ and contains $[W,F]$ since $F$ centralizes $K_a$ and normalizes $B$. Its image is normal in $N$ and has nontrivial image in the simple quotient by M4. Thus it projects onto $N$, using perfectness once more.

Take a nontrivial involution of $N$ fixed by $a$. One exists by parity on the odd number of involutions of the even group $N$. If $Z(N)\ne1$, take such an involution in the $2$-group $Z(N)$ instead. The subgroup $C_B(K_a)$ is $a$-stable and projects onto $N$ with odd kernel. The indicated involution has a fixed lift by parity and taking the $2$-part gives a fixed involution lift $x$. This $x$ lies in $C_{R_a}(b)$ because $x$ centralizes $a,b,K_a$ and $K_a$ projects onto $L_a$. In $X_b$ its action on every selected component other than $N$ is trivial. By M5 there are no other active components, and its action on $N$ is nontrivial. The latter excludes the central choice and proves $Z(N)=1$.

If $[B,U_b]=1$, the centre of $B$ contains the kernel of $\pi_b$ there. Thus $B=C_B(K_a)Z(B)$ and perfectness gives $B=C_B(K_a)$. Finally the counting lemma in $X_b$ gives $h(\langle a,b\rangle)=k-1$. Applying it in $X_a$, every interchanged pair costs one from $k$ and every invariant component acted on nontrivially also costs one. This proves the two alternatives. $\square$

For example (3) follows if the corresponding individual lifts satisfy the centralization conclusion of [T07](../T07/Normalizer.md) at every $f$. Their join is normal in $H_f$, perfect and of odd index in the full preimage of $L_f$, hence is $K_f$. The sufficient fixed-group hypothesis (4) must be checked on the actual cover type and the faithful four of M4. If every such factor has nontrivial centre, M6 excludes this crossing. For a centreless factor it still permits commuting actual lifts.

## 6. A reciprocal pair without a rank-three hypothesis

For this paragraph choose a single simple type $S$ and all its covers, with $k=1$. Assume at every $t\in\Delta$ that $[K_t,U_t]=1$. Thus $K_t$ is quasisimple, as its kernel on the quasisimple $L_t$ is central and a central preimage of the centre is central by perfectness. Suppose a large crossing $a,b,F$ satisfies (4) for the single factor at $b$. Assume also that $S$ has a four whose three involution centralizers generate $S$.

**M7.** Under [T08 G](../T08/05-Reciprocal.md) and [H](../T08/06-Pairs.md) this configuration is impossible. The oddness of the completion in G is automatic, even when both elementary groups used have rank two.

*Proof.* Put $A=K_a$ and $B=K_b$. M6 gives $[A,B]=1$. Their centres are odd. Otherwise, for instance, choose an involution in $Z(A)$ fixed by $b$, possible since $b\in H_a$ normalizes $A$ and the involutions of $Z(A)$ have odd cardinality. It centralizes $a,b,A,B$, so belongs to the odd $R_a\cap R_b$, a contradiction. The other case is symmetric. Thus $L_a,L_b$ are both simple of type $S$. One may restrict $\Delta$ to all its occurrences of this simple cover type. By (M) this restriction is invariant under conjugation and closed under matching, with the same common-centralizer identities. The action kernel of $H_t$ on $L_t$ is $R_t$ and equals $C_{H_t}(K_t)$ by central displacement.

Choose an involution $x\in C_B(a)$ by parity, since $a$ normalizes $B$. Then $x\in R_a$, and by (M) and the centralization assumptions, $K_x=A$. Every involution in a Sylow $2$-subgroup $P$ of $B$ containing $x$ has the same property. Indeed first take $z$ an involution of $Z(P)$. It centralizes $x$ and $A$ and hence lies in $R_x$, so $K_z=A$. All involutions of $P$ lie in $R_z$, giving the assertion even when some of the named points coincide. Similarly one finds a Sylow $2$-subgroup $T$ of $A$ all of whose involutions have lift $B$.

The projections $P\to L_b$ and $T\to L_a$ identify these groups with Sylow subgroups because the respective kernels are odd. Move the given generating four of $S$ by Sylow conjugacy into the image of $P$, and likewise into the image of $T$. Write $F_0\le P$, $E_0\le T$ for their inverse images. They commute. For $f\in F_0^\#$, $e\in E_0^\#$ one has $K_f=A$, $K_e=B$, hence
$$
 F_0\le R_f\cap K_e,\qquad E_0\le R_e\cap K_f.
$$
The points are distinct since $A\cap B$ is central of odd order, and they cross since matching would give $A=B$, impossible for commuting nonabelian groups. The projection of $E_0$ in $L_f$ is obtained from the identification $A/O(A)\simeq L_f$, and likewise for $F_0$ in $L_e$. This proves both generation requirements of G, with their actual markings transported from $L_a,L_b$.

Finally $C_G(AB)$ is odd. Any involution there would centralize $f,e$ and each of their lifts, hence lie in $R_f\cap R_e$. Moreover
$$
       \langle U_f\cap U_e:f\in F_0^\#,\ e\in E_0^\#\rangle
                        \ \le\ C_G(AB)
$$
since $U_f$ centralizes $A$ and $U_e$ centralizes $B$. This proves exactly (G3)'s oddness, so T08 G and H give the contradiction. $\square$

Thus at this singleton, with the actual centralization hypothesis throughout $\Delta$, it suffices to have fixed-group generation on the delivered four and some generating **internal** four of the simple quotient. When generation holds at every four of automorphisms and the simple quotient contains a four, both tests follow. The proof does not assume that the initial crossing was internal.

## 7. Uses and limits

Regardless of the size of $k$, the precise remaining alternative to M3 is some $t$ at this maximum with $r_2(C_{X_t}(L_t))=1$. The rank is never zero since $\pi_t(t)$ is central. If $k>1$ and all selected factors have rank at least two, this alternative is compatible with each **individual** centralizer having rank at least two. In particular one must not apply a rank-one recognition result for an individual component to the product. Conversely, for $k=1$ the alternative gives a normal component of $X_t$ with precisely the rank-one hypothesis, irrespective of the presence of unselected components.

In M4 an application of a fixed-group generation theorem to the simple quotient still needs passage to the indicated cover and its preimage. Even when those fixed groups generate, a normalizer statement about a restriction in (M) need not normalize the unrestricted lift.

All indices, supports and incidences used here are bounded by iterating conjugation on the original table, counting at most $2^{|G|}$ subgroup masks per quotient and using the preimage procedure of [A2](Assembly.md). A cover or simple type can be tested by all bijections on the finite tables. In particular there is no need to maximize a name or an unbounded presentation witness. The additional choices for the selected types are sublists of a bounded occurrence list. Every simple section of an $X_t$ lies over a proper subgroup of $G$. The argument supplies constraints on these sections and their involution actions, without inferring an ambient catalogue witness from a section witness.
