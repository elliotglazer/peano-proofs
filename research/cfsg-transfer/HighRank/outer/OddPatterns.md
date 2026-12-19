# Transport of actions on odd subgroups

## 1. Data and the theorem

Use [LocalTransfer §§4–5](LocalTransfer.md) with its maximum $m>1$ and any selected class closed under larger central covers. At a nontrivial $2$-subgroup $A$ of the finite group $G$ write
$$
        H_A=C_G(A),\qquad U_A=O(H_A),\qquad
        L_A=\prod_{K\in\mathcal K_A}K,\qquad B_A=[L_A,U_A],
$$
where $\mathcal K_A$ consists of **all** selected canonical lifts at $A$, including the quasisimple ones. Thus $B_A$ is exactly $B(A)$ of LocalTransfer, by (8) there. The inclusion of inactive lifts ensures
$$
           L_P\le L_A,\qquad B_P\le B_A\quad(1\ne A\le P
                                    \text{ two-groups}).          \tag{1}
$$
These are the product and commutator assertions of LocalTransfer. In particular they do not require $A\triangleleft P$.

Fix any isomorphism-invariant test on pairs $(X,J)$ consisting of a finite odd group $X$ and a subgroup $J\le\operatorname{Aut}(X)$. Require the test to imply $[X,J]=X$. At $A$ use
$$
 \begin{split}
     \mathcal X_A&=\{ X\le U_A : \text{some subgroup of }N_{L_A}(X)
               \text{ induces an allowed }J\text{ on }X\},\\
     Y_A&=\langle X:X\in\mathcal X_A\rangle .                      \tag{2}
 \end{split}
$$
Only the induced action matters. For example the test may prescribe the isomorphism type of $X$ together with its permutation action by $J$. Every witness $X$ belongs to $B_A$ by the commutator condition. Thus $Y_A\le B_A$ is odd. It is normal in $H_A$ and invariant under $N_G(A)$ by transport.

**Theorem.** For $1\ne A\le P$ as in (1) we have
$$
 \begin{split}
 &\mathcal X_P\subseteq\mathcal X_A,\qquad Y_P\le Y_A,\\
 &P\le C_G(Y_A)\quad\Longleftrightarrow\quad
           Y_P=Y_A\quad\Longleftrightarrow\quad
           \mathcal X_P=\mathcal X_A .                           \tag{3}
 \end{split}
$$
When there is equality the two full products $L_A,L_P$ induce the **same subgroup of $\operatorname{Aut}(Y_A)$**. Moreover, on the members of $\mathcal K_A$ acting nontrivially on $Y_A$, the individual action images correspond bijectively with those at $P$. No assumption that $Y_A$ is a Hall subgroup, nilpotent or even subnormal in $L_A$ is needed.

## 2. Transport with a prescribed odd subgroup

The following statement does not depend on the choice of test. Let $Y\triangleleft H_A$ be odd and suppose $P\le C_G(Y)$. Then $Y\triangleleft H_P$ since $H_P\le H_A$. Write $\rho$ for conjugation on $Y$.

Suppose first $A\triangleleft P$. For $K\in\mathcal K_A$ with $\rho(K)\ne1$ we have
$$
 \begin{gathered}
      P\le N_G(K),\qquad [P,K]\le O(K),\\
      K_P=C_K(P)^{(\infty)}\in\mathcal K_P,\qquad
      \rho(K_P)=\rho(K),\qquad K_P/O(K_P)\simeq K/O(K).           \tag{4}
 \end{gathered}
$$
For the first line every $x\in P$ permutes the selected lifts at $A$ and centralizes $Y$. Hence $\rho(K^x)=\rho(K)$. Distinct lifts normalize one another with odd commutator, so they cannot induce the same nontrivial perfect image. Thus $x$ normalizes $K$. The map from $K/O(K)$ onto $\rho(K)/O(\rho(K))$ has central kernel by quasisimplicity and odd solvability. The action of $x$ on the target is trivial, so its action on $K/O(K)$ is trivial by perfectness and central displacement.

Now use the map
$$
                        K\longrightarrow K/O(K)\times\rho(K).
$$
Its image is fixed pointwise by $P$. Each nonempty fiber has odd size, so contains a $P$-fixed element. Both projections are therefore surjective on $C_K(P)$ and then on its terminal derived group since both targets are perfect. Intersecting a subnormal chain for $K$ with $H_P$ gives subnormality of $C_K(P)$ there. Its perfect residual $K_P$ has odd kernel over $K/O(K)$, necessarily its odd core. Subnormality gives $O(K_P)\le U_P$, and the reverse inclusion for $K_P\cap U_P$ is immediate. Hence $K_P$ is a canonical lift at $P$ of exactly the same selected type. This proves (4).

Every $K'\in\mathcal K_P$ moving $Y$ has a moving lift in its support at $A$, by the product assertion in LocalTransfer §4. Each moving lift $K$ there already supports the lift (4) at $P$, which has that single supporting coordinate. Disjointness of supports now gives $K'=K_P$. Thus (4) is bijective on the moving lifts. In particular $\rho(L_A)=\rho(L_P)$.

For arbitrary $A\le P$ use normalizer growth to choose a chain of normal steps as in LocalTransfer. The same $Y$ is odd normal in all the intermediate centralizers and the bijections compose. In fact the final perfect lift is still $C_K(P)^{(\infty)}$. Indeed it lies in $K\cap H_P$, is perfect, and maps onto $K/O(K)$ with odd kernel by iterating (4). It is therefore contained in the terminal derived group of $K\cap H_P$. Conversely at each step the terminal derived group of $K\cap H_P$ remains inside the terminal derived group at that step by perfection and containment in the next fixed group. This proves the assertion, without requiring that $P$ normalize $K$ for arbitrary $A\le P$.

## 3. Proof and maximal normalizers

By (1), each $X\in\mathcal X_P$ lies in $B_P\le B_A\le U_A$ and its actor in $L_P$ lies in $L_A$. This proves both inclusions in (3). If $P$ centralizes $Y_A$, apply §2 with $Y=Y_A$. Each $X\in\mathcal X_A$ lies in $Y_A\le U_P$, and the equality of action images on $Y_A$ gives the identical induced action on $X$ from a subgroup of $L_P$. Explicitly take the preimage in $L_P$ of the image on $Y_A$ of the original actor. Thus $X\in\mathcal X_P$. The other implications in (3) follow from $Y_P\le H_P$ and the definitions.

Choose an involution $t$ maximizing $|Y_t|$, using the shorthand for $A=\langle t\rangle$, and assume $Y=Y_t\ne1$. Then for **every** nontrivial $2$-subgroup $P\le C_G(Y)$,
$$
         Y_P=Y,\qquad \mathcal X_P=\mathcal X_t,\qquad
         N_G(P)\le N_G(Y).                                      \tag{5}
$$
Indeed for $u$ commuting with $t$ in this centralizer use (3) at $\langle t,u\rangle$ and maximality to identify the two values and both witness lists. A central involution of a Sylow subgroup through $t$ connects it to all involutions of that Sylow subgroup. Conjugation within $C_G(Y)$ preserves $Y$ and all its subgroups pointwise, so the same holds at every involution there. Apply (3) once more inside $P$ and use invariance by $N_G(P)$. In the same argument the image on $Y$ of the full product and the list of individual nontrivial perfect action images are unchanged, including under $C_G(Y)$-conjugacy.

An involution in $C_G(Y)\cap C_G(Y)^g$ recovers $Y$ and $Y^g$ by (5), hence $g\in N_G(Y)$. In particular
$$
         N_G(C_G(Y))=N_G(Y),\qquad
         |C_G(Y)\cap C_G(Y)^g|\text{ is odd if }g\notin N_G(Y).
                                                                    \tag{6}
$$
This is tightness for the normalizer of the chosen odd subgroup. It asserts no strong embedding.

## 4. Some tests

**One prime and one inversion.** For a fixed odd prime $p$ take $X$ cyclic of order $p$ and $J$ generated by inversion. Equivalently an element of $2$-power order in $L_A$ inverts $X$. Indeed any witness acting by inversion has a $2$-part still acting by inversion. The subgroup $Y_A$ is generated by the indicated order-$p$ lines. If $B_A\ne1$ then this test is nonempty for at least one prime $p$. The action of $L_A$ on $B_A$ is nontrivial since $[B_A,L_A]=B_A$. This image is perfect so contains an involution by odd solvability. Choose a lift of $2$-power order. On $B_A$ it inverts a nonidentity displacement $b^{-1}b^x$, and a subgroup of some prime order in this cyclic group gives the desired witness. The normalizer theorem (5)–(6) can therefore always be run with a single prime if some selected lift is active. A subgroup generated by these lines need not be a $p$-group.

**Generation by specified orders.** Instead require that $X$ be generated by elements of orders in a specified set, with an arbitrary actor satisfying $[X,J]=X$. Or prescribe that $X$ be elementary abelian and that $J$ act irreducibly and nontrivially on $X$. The proof did not require any closure property under products or normal closures of groups passing the test.

**The full obstruction.** With no restriction except $[X,J]=X$ we recover $Y_A=B_A$ by $[L_A,B_A]=B_A$. For a fixed set of primes $\pi$, requiring $X$ generated by elements of prime-power order at primes in $\pi$ gives the subgroup $Q$ of $B_A$ generated by all its $\pi$-elements. To see this, $Q$ is normalized by $L_A$ and $[Q,L_A]=Q$. In fact, modulo $[Q,L_A]$ its image is central in the image of $B_A\le L_A$, so abelian and a $\pi$-group. The quotient of $B_A$ by $Q$ is a $\pi'$-group, hence the central Hall subgroup in this image has a unique normal complement by coprime splitting. Projection onto that Hall subgroup is then $L_A$-equivariant and has trivial action of $L_A$ on its target. Since $[B_A,L_A]=B_A$ this projection is trivial. Thus $Q$ itself passes the stated test, proving the equality.

## 5. The nilpotent residual

A further choice uses only the action of the odd group $B_A$ in the role of the actor. Let $Y_A=\gamma_\infty(B_A)$, the last term of the lower central series. It is the largest normal subgroup $Y$ of $B_A$ with $[B_A,Y]=Y$. This assignment still satisfies (3) for the subgroup value, and (5)–(6) apply without reference to the witness list.

The downward inclusion follows from (1) and monotonicity of the lower central series. For the other direction suppose $A\triangleleft P$ and $P$ centralizes $Y=Y_A$. Let $\rho$ denote the action on $Y$. We know $\rho(L_A)=\rho(L_P)$ by §2. Also $\rho(U_A)=\rho(C_{U_A}(P))$ by lifting through the odd kernel of the action on $Y$. The latter fixed group is contained in $U_P$. Therefore
$$
             \rho(B_A)=[\rho(L_P),\rho(C_{U_A}(P))]
                            \le\rho(B_P)\le\rho(B_A).
$$
Thus $[B_P,Y]=Y$. In particular $Y\le B_P$ since $B_P$ is normal in $H_P$ and $Y\le H_P$. Iterating the commutator identity gives $Y\le\gamma_\infty(B_P)$. This proves equality for one normal step and hence for every inclusion by a normal chain. All remaining assertions follow as in §3. If $Y_A\ne1$ some selected lift acts nontrivially on it since $[B_A,Y_A]=Y_A$.

## 6. Exact choice of lifts at the normalizer

For any of the maximal choices in §3 or §5 set $N=N_G(Y)$, $H=C_G(Y)$, $W=O(N)$ and $R=O(H)$. Write a bar for images in $N/W$. For each $1\ne P\le H$ of $2$-power order let $\mathcal M_P$ be the set of $K\in\mathcal K_P$ with $[K,Y]\ne1$. There is a bijection
$$
 \begin{split}
  &\{L:\ L\text{ a component of }N/W\text{ of a selected involution type},
                               \ L\not\le\bar H\}
       \longrightarrow\mathcal M_P,\\
  &\hspace{36mm} L\longmapsto C_{\widetilde K_L}(P)^{(\infty)} ,
 \end{split}                                                     \tag{7}
$$
where $\widetilde K_L$ denotes the canonical lift in $N$. The lift at $P$ projects onto exactly $L$, with kernel its own odd core. Also $[\widetilde K_L,H]\le R$.

Here is the verification of the change of hypotheses from [DefectNormalizer §2](DefectNormalizer.md). We have $H_P\le N$ by (5), so $H_P=C_N(P)$ and $Y\le U_P$. Every $K\in\mathcal M_P$ has a nontrivial perfect action on $Y$, whereas $HW$ has solvable action. Thus its image in $N/W$ is outside $\bar H$. The coordinate proof there gives a single full component outside $\bar H$, and §2 identifies its type with one at an involution of $P$. Conversely every such component centralizes $\bar H$. Its fixed canonical lift as in (7) cannot centralize $Y$ since it projects onto that component. This proves (7), including the kernel and commutator assertions.

This normalizer also admits a direct action-image description. In the projection
$$
                    N/W\ \longrightarrow\ N/(HW)
$$
the kernel is $\bar H$ and the target is the action of $N$ on $Y$ modulo the image of $W$. We make the more precise comparison through the image of a Sylow centralizer below.

Take $P\in\operatorname{Syl}_2(H)$, necessarily nontrivial. Write $Q=N/H$, the action group on $Y$, and $J=C_N(P)H/H\triangleleft Q$. By [SylowKernel (1)–(3)](SylowKernel.md), at this $P$ **every** canonical lift in $\mathcal K_P$ moves $Y$, because a lift acting trivially would lie in $C_H(P)$, which has a central Sylow subgroup and is solvable. Moreover the list in (7) projects onto exactly the corresponding components of $Q/O(Q)$ contained in the image of $J$, with central $2$-kernels. To read the selection in this last statement, use the full preimage in $C_G(P)/O(C_G(P))$ and its terminal derived group. Its kernel to the component in the action quotient is a subgroup of the image of $Z(P)$. If $P$ has at most two generators, every component of $Q/O(Q)$ is accounted for before the selection, and every simple quotient order there is at most $m$.

In particular at such a Sylow subgroup there can be no inactive selected lift, even if inactive selected lifts coexist with moving ones at individual involutions. This result distinguishes the full perfect list at the Sylow subgroup from its restriction to one involution.

## 7. Arithmetic scope

All tests above are finite when the prescribed predicate on actions is bounded on the supplied tables. Each $X$ uses a mask on at most the ambient group order $n$, and the acting subgroups in (2) are subgroups of $G$ with images of order at most $n$. One may store the permutation action using at most $n^2$ entries. The line test uses primes at most $n$, one cyclic subgroup and one inverting element. The lower central series and operator chains each use at most $n$ strict steps. The maximal choice in §3 is made after listing the values at involutions, and (1)–(3) compare actual subgroups. All uses are independent of the catalogue.
