# Components at fixed groups and 2-local subgroups

## 1. The operator theorem

Write $O(X)=O_{2'}(X)$ and $E(X)$ for the odd core and the layer of a finite group $X$. A component is a subnormal quasisimple subgroup. A **canonical lift** in $X$ is the terminal derived group of the preimage of a component of $X/O(X)$. It is subnormal and perfect and has odd kernel $O(K)=K\cap O(X)$ to its component. Indeed a characteristic subgroup of a subnormal subgroup is subnormal and a subnormal odd subgroup lies in the odd core. We use the elementary component rules of [Components §§1–2](../../B5/Components.md), Part I and [FixedAction §§7–8](FixedAction.md). There are no catalogue hypotheses.

Suppose a finite $2$-group $T$ acts on a finite group $X$ and a finite perfect group $D$ acts commuting with $T$. The two actions may have kernels. Then
$$
       [D,C_X(T)]\le O(C_X(T))
               \quad\Longrightarrow\quad [D,X]\le O(X).        \tag{1}
$$
Induct on $|T|$, with $T=1$ immediate. Take a central involution $v$ of $T$. The group $T/\langle v\rangle$ acts on $C_X(v)$ with the same fixed group and commutes with $D$ there. By induction $[D,C_X(v)]\le O(C_X(v))$. Apply the unrestricted theorem of FixedAction.

Consequently, if $O(X)=1$ and $K$ is a canonical lift in $C=C_X(T)$, then
$$
 \begin{split}
 &K\le Y\text{ or }[K,Y]=1
             \qquad(Y\triangleleft X,\ Y\text{ invariant under }T),\\
 &K\le E(X).                                                   \tag{2}
 \end{split}
$$
For the first line, the component modulo $O(C)$ lies in or centralizes the image of the normal subgroup $C_Y(T)$. In the first case $K\le YO(C)$ implies $K\le Y$ by odd solvability and perfectness. In the second case $[K,C_Y(T)]\le O(C)\cap Y\le O(C_Y(T))$. Use (1) with $D=K$ and $O(Y)=1$. For the second line of (2) take $Y=O_2(X)E(X)$, whose centralizer lies inside it by [Components §3.1](../../B5/Components.md). The perfect subgroup $K$ then lies in $E(X)$.

For arbitrary $X$ first pass to $X/O(X)$. The map on fixed groups is onto by parity in each invariant odd fiber and has odd kernel, hence identifies the two quotients of the fixed groups by their odd cores. It maps corresponding canonical lifts onto one another since a surjection maps terminal derived groups onto terminal derived groups. In particular (2) supplies containment **modulo $O(X)$** in this case.

## 2. Exact coordinates

Assume $O(X)=1$. The action of $T$ on the components of $X$ has orbits $\Lambda$. For one representative $L\in\Lambda$ put
$$
      S=L/Z(L),\qquad T_L=\{t\in T:L^t=L\},\qquad F=C_S(T_L).
$$
Use the induced action on $S$. Then there is a bijection
$$
  \left\{\text{components of }C_X(T)/O(C_X(T))\right\}
    \ \longleftrightarrow\
  \coprod_\Lambda \left\{\text{components of }F/O(F)\right\}.    \tag{3}
$$
On canonical lifts the map is a surjection from the lift on the left onto the corresponding lift on the right with **central $2$-kernel**. In particular the two odd cores of these lifts map isomorphically, including their commutator subgroups with the lifts. This is stronger than containment in the layer, since a perfect subnormal subgroup of a fixed group may still have a noncentral odd kernel.

Here is a proof. Put $P=E(X)$ and $P_\Lambda=\prod_{L'\in\Lambda}L'$. In $P/Z(P)$ use the direct simple coordinates. The centers of the component products are $2$-groups since they are subnormal and $O(X)=1$. The subgroup
$$
                          A_\Lambda=C_{P_\Lambda}(T)
$$
is normal in $C_P(T)$, itself normal in $C_X(T)$. The product of the $A_\Lambda$ contains $C_P(T)'$. Indeed fixed words decompose into one factor from each orbit product, each fixed up to the center of its product. Commutators of two such words split into exactly fixed commutators on each orbit. Thus a canonical lift $K$ as in (2) lies in this product.

Projection of $A_\Lambda$ on the $L$-coordinate has central $2$-kernel, since a zero coordinate forces every coordinate there to be trivial by transitivity. Write $F_0$ for its image. We have
$$
                       F'\le F_0\le F.                         \tag{4}
$$
On the preimage of $F$ in $L$ each displacement by $t\in T_L$ is a homomorphism into $Z(L)$. Hence $F'$ is covered by $C_L(T_L)$. For such an exactly fixed element $x$, the word
$$
                   \prod_{g\in T_L\backslash T} x^g
$$
is fixed by $T$ and has the prescribed simple coordinate. Here the factors are indexed by cosets $T_Lg$, and commute because there is one per component. This proves (4) without any fixed-lift assertion through an even kernel.

Choose a nontrivial coordinate of $K$, possible since $K$ is perfect and nontrivial. Its image $B$ is perfect. Projection on that coordinate of $C_P(T)$ is between $F_0$ and $F$, hence normal in $F$. Intersect a subnormal chain for $K$ with $C_P(T)$ and project to see that $B$ is subnormal in $F$. The subgroup $K\cap A_\Lambda$ still maps onto $B$. Indeed start at $C_P(T)$ with $A_\Lambda$, whose image contains $B$ by (4), and descend the chain. At each step commute the current intersection with $K$. The result belongs to the intersection at the next step by normality there, and covers $[B,B]=B$. Every proper normal subgroup of $K$ is solvable, since it maps into the center of $K/O(K)$ or else surjects there, making the quotient of $K$ solvable and perfect. Therefore $K\le A_\Lambda$. This proves uniqueness of the orbit and the central $2$-kernel assertion on $K\to B$.

For precision, under a central $2$-kernel the preimage of an odd normal subgroup has central Sylow $2$-subgroup and hence has a characteristic normal odd complement by transfer. It follows that $O(K)$ maps isomorphically onto $O(B)$. The group $B/O(B)$ is a nontrivial central quotient of $K/O(K)$ and a component of $F/O(F)$ by subnormality. Since $B$ is perfect it is the canonical lift, by taking the terminal derived group of $B O(F)$.

Conversely let $B$ be a canonical lift in $F$. Then $B\le F'\le F_0$. Take the terminal derived group $K$ of its full preimage in $A_\Lambda$. This maps onto $B$ with central $2$-kernel. Its subnormality in $C_X(T)$ follows by lifting a chain inside $F_0$ and using $A_\Lambda\triangleleft C_P(T)\triangleleft C_X(T)$. The same central-kernel argument gives $O(K)\simeq O(B)$ and a central extension $K/O(K)$ of the quasisimple $B/O(B)$. The former is quasisimple since the preimage of the center is central by perfectness. Thus $K$ is a canonical lift on the left. Any perfect lift surjecting onto $B$ through this central kernel must be that terminal derived group. This proves (3) in both directions.

## 3. The order comparison

Suppose $K$ in (3) has simple quotient of order $m$, meaning
$$
                         m=|(K/O(K))/Z(K/O(K))|.
$$
Then $m\le |S|$ for the supporting coordinate, with equality precisely when $T_L$ acts trivially on $S$ and $B=S$. Indeed $m\le |B|\le|F|\le |S|$, and $S$ is simple. In equality $T_L$ acts trivially also on $L$ by perfectness. The lift $K$ is exactly
$$
             \left\{\prod_{g\in T_L\backslash T} x^g : x\in L\right\}.       \tag{5}
$$
The displayed image is perfect, surjects onto $S$ and lies in $A_\Lambda$. Its kernel from $L$ is central. Thus $K$ is quasisimple, $O(K)=1$, and each supporting $L$ maps onto $K$ by a central quotient. The kernel may be nontrivial even though all the simple projections are full.

For an ambient $X$ with odd core, use §1 to read this in $X/O(X)$. If $K$ is now an actual canonical lift in $C_X(T)$ and equality holds on its supporting coordinate there, then $O(K)\le O(X)$ and $K/O(K)$ is the diagonal (5). This follows from the odd kernel of the map to the corresponding lift in $X/O(X)$ and the absence of odd core in (5).

## 4. Normalizers and nested subgroups

In a finite group $G$ let $A$ range over $2$-subgroups, allowing $1$. Write
$$
      H_A=C_G(A),\qquad U_A=O(H_A),\qquad X_A=H_A/U_A .
$$
A canonical lift at $A$ means one in $H_A$. The list of these **actual subgroups** does not change if $H_A$ is replaced by any group $H$ with
$$
                       A H_A\le H\le N_G(A).                    \tag{6}
$$
In fact $H_A\triangleleft H$ and $O(H_A)=H_A\cap O(H)$. Since $A\triangleleft H$, every component modulo the odd core centralizes its image by the component dichotomy. Thus every canonical lift in $H$ centralizes $A$, as its commutators with $A$ belong to $A\cap O(H)=1$. Such a lift is in $H_A$ and is canonical there by the normal subgroup formula for the odd core and intersection of subnormal chains. Conversely a component modulo the odd core of $H_A$ is a component in the quotient for $H$ by subnormality, with identical canonical lift by perfectness and odd solvability.

One must keep the lower bound in (6) for nonabelian $A$. For example take $A$ to be the central product of five copies of the quaternion group of order eight identifying their central involutions. Let $A_5$ permute the five factors in $G=A\rtimes A_5$. Every nonidentity permutation acts nontrivially on $A/Z(A)$ whereas every inner automorphism acts trivially there. Thus $H_A=Z(A)$, yet $Z(A)\times A_5$ contains a component.

For $A\triangleleft P$ with $P$ a $2$-group, $P/A$ acts on $H_A$ with fixed group $H_P$. Let $m(A)$ be the largest simple quotient order of the components of $X_A$, with value $1$ for the empty list. By §§1–3
$$
                    m(P)\le m(A)
                         \qquad (A\le P).                      \tag{7}
$$
Indeed the normal case follows immediately and one iterates it on a chain from $A$ up to $P$ by normalizer growth. Thus the maximum $m$ over all nontrivial $2$-subgroups is the maximum at involutions, equally for their centralizers or normalizers.

Fix $m>1$. Select any collection of quasisimple groups of this simple quotient order closed under isomorphism and larger central covers among the components in question. One may start with any choice as in [Defect §1](../lifting/Defect.md) at involutions and include every component at a nontrivial $2$-subgroup mapping onto a selected one. This adds no new choice at the involutions. In what follows $1\ne A\le P$ throughout.

To each selected canonical lift $K$ at $P$ assign its support at $A$, the set of components of $X_A$ onto whose simple coordinates $K$ projects nontrivially. The following assertions include that the projection is defined.

* The image of $K$ in $X_A$ lies in its layer, is isomorphic to $K/O(K)$ and maps onto each simple coordinate in its support. In particular $O(K)\le U_A$.
* Each supporting component maps onto $K/O(K)$ by a central quotient, and is selected. Supports of distinct selected lifts at $P$ are disjoint.
* The group $K$ lies in the product of the canonical lifts at $A$ of the components in its support. On a chain $A\le A_1\le P$ its support at $A$ is the disjoint union of the supports at $A$ of those lifts at $A_1$ that support it.

For a normal step these assertions follow from (3)–(5), since equality of simple quotient orders forces an entire orbit and the full simple fixed group in one coordinate. For the product assertion let $J$ be the product of the lifts in the support. Each lift normalizes all the others and is normalized by $U_A$ by the definition using a full preimage. Hence $K\le J U_A$ gives $K\le J$ by solvability of $J U_A/J$.

Here are details for iterating. Suppose the assertions hold for $P,A_1$ and $A_1,A$. In $X_A$ the images of the supporting lifts at $A_1$ are quasisimple with disjoint simple supports. They commute since their commutators lie in the layer center and the groups are perfect. In particular the product of these lifts at $A_1$ maps to the direct product of their images modulo their centers in $X_A$. Its kernel in each coordinate corresponds exactly to the kernel of the analogous simple coordinate at $A_1$. This follows on each lift from its odd kernel and the isomorphism on its quasisimple quotient, and on the other lifts from disjointness. Hence the projection of $K$ onto every resulting simple coordinate is surjective, there are no further coordinates, and the new supports are disjoint. The group $O(K)$ lies in $U_{A_1}$, so projects trivially on all these coordinates and lies in $U_A$ since the layer center in $X_A$ is a $2$-group. Conversely $K\cap U_A\le O(K)$. Composition gives the central quotients from the supporting components. This proves all assertions, first on any chain of normal steps and then for any intermediate $A_1$, since the support is intrinsic.

## 5. Movement of the odd obstruction

For a selected lift $K$ at $A$ put $B(K)=[K,O(K)]$. Call $K$ active when $B(K)\ne1$. Equivalently $K$ fails to be quasisimple. Let $\mathcal A(A)$ be the set of active selected lifts and put
$$
             D(A)=\prod_{K\in\mathcal A(A)}K,\qquad
             B(A)=\prod_{K\in\mathcal A(A)}B(K).
$$
The empty products are $1$. These are actual subgroups, with $B(A)$ odd and $B(A)\le D(A)$, normalized by $N_G(A)$. As in [Defect §2](../lifting/Defect.md),
$$
       [K,U_A]=B(K)=[K,B(K)],\qquad
       [D(A),U_A]=B(A)=[D(A),O(D(A))].                         \tag{8}
$$
Indeed the displacement on $K/B(K)$ by $U_A$ is central, hence trivial by perfectness. Repeating modulo $[K,B(K)]$ for the action of $O(K)$ gives the second equality. The product identities follow since $D(A)$ is normal in $H_A$, $O(D(A))\le U_A$ and $B(A)\le O(D(A))$.

For any inclusion $1\ne A\le P$ we have
$$
 \begin{split}
    B(P)&\le B(A),\\
    B(P)=B(A)
      &\quad\Longleftrightarrow\quad P\le C_G(B(A))\\
      &\quad\Longleftrightarrow\quad P\le C_G(D(A))\\
      &\quad\Longleftrightarrow\quad\mathcal A(P)=\mathcal A(A).
 \end{split}                                                   \tag{9}
$$
The first line follows for each $K$ at $P$ from $O(K)\le U_A$, the product assertion of §4 and (8), including the possibility of inactive supporting lifts.

Suppose $A\triangleleft P$ and $P$ centralizes $B(A)$. For every active $K$ at $A$, its action on $B(A)$ has a nontrivial perfect image by (8). An element $x\in P$ permutes the selected lifts, and $K^x$ induces exactly the same image. If distinct, their odd commutator would induce this entire image, impossible by odd solvability. Thus $x$ normalizes $K$. It acts trivially on $K/O(K)$ since it does so on the nontrivial perfect image modulo its odd core, a central quotient of $K/O(K)$. Here and below an automorphism of a perfect group trivial on a central quotient is trivial by central displacement. Applying that observation again on $K/B(K)$ gives $k^{-1}k^x\in B(K)$ for every $k\in K$. The displacement is fixed by $x$, has odd order and is killed by $|x|$, so is trivial.

Whenever $P$ centralizes $D(A)$, each active lift at $A$ is contained in $H_P$. It remains subnormal there by intersecting chains. Its odd core lies in $U_P$ by subnormality, so its image is a component at $P$ with the same canonical lift. There are no further active lifts at $P$, since each needs an active supporting lift at $A$ by (8), and the existing lifts already use every active support. This proves the forward implications in the normal case. For arbitrary inclusion use normalizer growth along a chain as in §4, carrying the same $B(A)$ and the same active lifts at each stage. The reverse implications follow from the definitions.

In particular choose $t$ maximizing the nontrivial value $|B(\langle t\rangle)|$ among involutions. For every nontrivial $2$-subgroup $P\le C_G(B(\langle t\rangle))$ one has
$$
           B(P)=B(\langle t\rangle),\qquad
           \mathcal A(P)=\mathcal A(\langle u\rangle)
                 \quad (u\text{ any involution of }P).          \tag{10}
$$
Indeed already for an involution $u$ commuting with $t$ in this centralizer, (9) at $\langle t,u\rangle$ gives the same odd subgroup and the same active set at both ends by maximality. A central involution in a Sylow subgroup through $t$ propagates this to all involutions of that Sylow subgroup, and conjugacy preserves the odd subgroup everywhere in its centralizer. Apply (9) with $\langle u\rangle\le P$ to finish. For the dependence of $\mathcal A(P)$ on the choice of Sylow subgroup see [DefectNormalizer](DefectNormalizer.md).

## 6. Reducing a lifting test to involutions on simple sections

For a finite group $Y$ let $\mathcal B(Y)$ mean that every canonical lift in $Y$ is quasisimple. This is equivalent to
$$
                  E(Y/O(Y))=E(Y)O(Y)/O(Y).                     \tag{11}
$$
In one direction quasisimple lifts belong to the layer. In the other, any canonical lift lies in $E(Y)O(Y)$, hence in $E(Y)$ by perfectness and odd solvability. Since the layer centralizes every normal odd subgroup, the lift has central odd kernel and is quasisimple. We use also that each component in $Y$ maps to a component in $Y/O(Y)$ by subnormality and the centrality of the odd kernel on the component.

For $O(X)=1$, formula (3) gives an equivalence
$$
              \mathcal B(C_X(T))\quad\Longleftrightarrow\quad
              \mathcal B(C_{L/Z(L)}(T_L))
                    \text{ for every component orbit}.          \tag{12}
$$
Indeed the odd kernels of corresponding lifts map isomorphically, and so do their commutators. There is no maximal-order hypothesis.

Here is a sufficient test in terms only of simple groups with automorphisms of order two. Suppose $\mathcal B(X)$ and suppose
$$
          \mathcal B(C_S(v))\quad\text{for every nonabelian
          simple section }S\text{ of }X
          \text{ and every }v\in\operatorname{Aut}(S)
          \text{ of order two}.                                \tag{13}
$$
Then $\mathcal B(C_X(T))$ for **every** finite $2$-group of operators $T$.

To prove this first observe the following ascent. If $\mathcal B(Y)$ and $\mathcal B(C_{Y/O(Y)}(T))$ hold, then $\mathcal B(C_Y(T))$. In fact a canonical lift $K$ in $C_Y(T)$ projects onto the corresponding quasisimple lift downstairs by §1. This last lift is in the downstairs layer by (2). Thus $K\le E(Y)O(Y)$ by (11), and $K\le E(Y)$ by solvability as above. Its kernel in $O(Y)$ is central. This proves ascent. Apply it at $Y=X$ first for cyclic $T$ of order two using (12) and (13), allowing trivial induced action as well. For arbitrary nontrivial $T$ choose a central involution $v$. We now know $\mathcal B(C_X(v))$. Its simple sections still satisfy (13), so induction for $T/\langle v\rangle$ on $C_X(v)$ proves the assertion.

For example, under (13) on all proper simple sections of a nonabelian simple $G$, all **proper** subgroups $Y$ with $O(Y)=1$ satisfy $\mathcal B(C_Y(T))$ for any such action. This does not by itself give (13) on $G$ or $\mathcal B(C_G(t))$ at an involution of $G$. The normalizer result below the maximum uses the intrinsic data of §5 to enter a proper subgroup without assuming that subgroup has trivial odd core.

## 7. Finite interpretation and checks

With an ambient table of size $n$, each subgroup is represented by a mask on at most $n$ entries, each section by a pair of such masks and a least-representative table. Coset products in (5), supports and induced actions are found by finite multiplication and equality tests. A list of distinct subgroups has length at most $2^n$, and a strict subnormal, derived or normalizer chain has length at most $n$. Tests for central quotients and isomorphism can use function tables on at most $n$ representatives. A group of automorphisms can be listed among the at most $n!$ permutations. For a separately supplied abstract group of operators use its action image, or its given table as an additional bound. Induction in (1) and §6 strictly decreases the operator order and the new action is on a subgroup of the original group. Iteration in §§4–5 uses finite chains and tests on these same tables. This supplies bounded induction after the transfer of the component rules, odd solvability, transfer for a central Sylow subgroup and FixedAction. All exact equalities of subgroups in §§4–5 precede any identification by isomorphism.
