# The actual central module and maximal local components

This note supplements [Theorem K](Kernel.md) and [Lemmas A1–A4](Normalizer.md). We preserve the chosen Sylow group when passing from the test on an individual c-component to the action on the central elementary module of its local group.

## 1. The actual module

Let $L$ be a faithful witness and use the notation of [K §1](Kernel.md#1-statement).
$$
 X=\langle T,L\rangle,\qquad Q=O_2(X),\qquad
 F=\Omega_1 Z(Q),\qquad Y=X^{(\infty)},\qquad D=YQ/Q .
$$
Write $L_1,\ldots,L_m$ for the $T$-orbit of $L$, with $m=1$ or $2$. As in [K §2](Kernel.md#2-input-and-two-bounds) their images in $D/\operatorname{rad}(D)$ are exactly its simple direct factors.

**Lemma C1.** Every $L_i$ acts nontrivially on $F$. If the first or the quasisimple alternative of K holds, then
$$
        C_X(F)/Q\le Z(D),\qquad C_T(F)=Q .
 \tag{C1}
$$
When $[Z,L]\ne1$ with $Z=\Omega_1 Z(T)$, the same conclusions in (C1) hold with $F$ replaced by $V_X=\langle Z^X\rangle$. In particular $X$ is reduced in the sense of A in this case. In the paired case $Z(D)=1$. For each assertion about $F$ or $V_X$ we use the **actual** action before passing to a composition factor.

*Proof.* Conjugation by $Q$ fixes every simple factor of $D/\operatorname{rad}(D)$, so it normalizes every $L_i$ by the terminal-derived description in K. Consequently $[Q,L_i]\le Q\cap L_i=O_2(L_i)$. Put $E_i=\Omega_1 Z(O_2(L_i))$. On $E_i$ the $Q$ and $L_i$ actions commute. Thus the nontrivial $L_i$-action remains nontrivial on $C_{E_i}(Q)$ by the displacement filtration of [K §4](Kernel.md#4-reducing-a-noncentral-radical). Indeed each successive $Q$-fixed factor embeds $L_i$-equivariantly in a product of the preceding factor, and a perfect group fixing all factors is trivial in this binary unitriangular action. Now $C_{E_i}(Q)\le F$ since $E_i\le Q$. This proves the first assertion even in the exceptional radical case of K.

In the other cases $D$ is a quasisimple group with odd center or an actual direct product of two simple groups. The kernel $B$ on $F$ in $X/Q$ meets $D$ in $Z(D)$ or a subgroup thereof. Indeed a noncentral normal subgroup of a quasisimple group surjects onto the simple quotient and contains the derived group. In the product a nontrivial projection of a normal subgroup onto a simple coordinate gives the entire coordinate in the subgroup by commutation. Both alternatives would kill the action of some $L_i$. It follows that $[D,B]\le Z(D)$ and hence $[D,B]=1$ by perfectness of $D$. The centralizer $C_{X/Q}(D)$ has central odd subgroup $Z(D)$ and quotient a 2-group since $X/Y$ is a 2-group. It is the product of this central odd subgroup and a unique Sylow 2-subgroup. That Sylow subgroup is normal in $X/Q$, hence trivial. This proves (C1). Exactly the kernel argument applies if $L$ moves $Z$, since every $L_i$ then moves $Z$ by conjugacy and $V_X\le F$. $\square$

**Corollary C2.** If $L$ moves $Z$, one can select a witness moving $Z$ for the same simple quotient for which $C_T(V_X)=Q$ and $C_X(V_X)/Q$ is odd, writing $X,Q$ anew for that witness. A minimum-order faithful witness, with no requirement to move $Z$, gives the full (C1) on $F$.

*Proof.* In [K §4](Kernel.md#4-reducing-a-noncentral-radical), write $K$ for the smaller perfect subgroup and $L$ for the original one. The fact that $K$ maps onto the simple quotient does not alone ensure that it moves $Z$. To keep the moving-$Z$ property, instead take $X^*=N_X(C_T(V_X))$ from [A2](Normalizer.md#3-sylow-reduction-and-enlargement). Its quotient action on $V_X$ equals that of $X$ and has solvable kernel, by the odd-kernel assertion and I, Theorem 11.1. In the exceptional radical case $X$ has just one nonabelian composition factor, namely $L/\operatorname{rad}(L)$, and the same holds for the action since its restriction to $L$ is nontrivial. The group $X^*$ has that same single nonabelian composition factor and a c-component $K_*$ moving $Z$ by A3.

If $X^*<X$, $K_*$ is a local c-component and $\langle T,K_*\rangle$ is a proper subgroup of $X$. Its simple radical quotient is the indicated one by the single nonabelian factor. Repeat by strict descent if necessary. If $X^*=X$, then $X$ is reduced by A2. In all cases the stated conclusion follows. The unconditional minimum-order assertion on $F$ follows from K. $\square$

In the notation of K §4 the smaller group $K=H^{(\infty)}$ maps onto the simple quotient. This ensures that $K$ acts nontrivially on $V_X$ when $L$ does. It does not by itself imply that $K$ moves $Z$, since $V_X$ can be larger than $V_{\langle T,K\rangle}$. The additional [Theorem D](Moving.md) proves the missing preservation property and gives the stronger central-kernel conclusion for a selected moving-$Z$ witness.

## 2. Maximum by simple order

In this section use the numerical input [(O)](../../HighRank/outer/README.md) on the indexed nonabelian simple sections of proper subgroups. The exact inequality needed is that each nonabelian simple section of $\operatorname{Out}(S)$ has order less than $|S|$. The stronger numerical argument is recorded in [FullOuter](../../HighRank/outer/FullOuter.md) and the row map there. We state this input separately. For the applications here it is enough to check it on the simple factors below.

Write $s(L)=|L/\operatorname{rad}(L)|$ for each local c-component, including those which are not faithful witnesses. Order these components by the lexicographic pair $(s(L),|L|)$. Use $X=\langle T,L\rangle$, $Y=X^{(\infty)}$ and the $L_i$ as before. We again use [A](Normalizer.md) for the family $\mathcal H$ of subgroups through $T$ with nonidentity 2-core.

**Lemma C3.** Let $H\in\mathcal H$ contain $X$. Suppose $s(L)\ge s(K)$ for every c-component $K$ of $H$. Then $L$ is contained in one such $K$ with $s(K)=s(L)$, and $L$ surjects onto the corresponding simple factor of $H/\operatorname{rad}(H)$. If also $|L|$ is at least $|K|$ for c-components $K$ of $H$ tying at the first comparison, then $L$ itself is a c-component of $H$ and $Y\triangleleft H$.

*Proof.* Put $R=\operatorname{rad}(H)$ and use bars for images modulo $R$. The simple factors in the socle of $\overline H$ correspond to the c-components of $H$ by the radical correspondence in [B6, Theorem 3](../../B6/B6.md#4-faithful-locals-reduce-to-one-factor-or-two-exchanged-factors). Their direct product has trivial centralizer. Indeed a nontrivial centralizer would contain a minimal normal subgroup, all of which are in that centerless product by the minimal-normal argument of [Socle §1](../../B6/Socle.md). The product is nonempty since $L$ is perfect nontrivial. Each factor has at most two conjugates under $H$ by A1. Thus every $L_i$ acts individually on each factor by perfectness.

On a factor $S$ every $L_i$ has trivial outer image. For otherwise the image of its radical is solvable normal in that image, and the quotient must be the nonabelian simple group of order $s(L)$ since the image is perfect. This violates (O). In the inner group any nontrivial image has order at least $s(L)$ by the same reasoning. Hence such an image is all of $S$, with $|S|=s(L)$, and the projection kernel in $L_i$ is its radical. Consequently each $\overline L_i$ is a full diagonal copy of its simple quotient on a nonempty set of factors. Indeed one can realize the tuple of inner automorphisms by an element of the socle and then use triviality of the centralizer. The projection kernels just computed are identical on all nonzero coordinates.

The supports of different $\overline L_i$ are disjoint. To see this, the image of $Y$ lies in the socle and projects onto each used coordinate. Hence the image of $\operatorname{rad}(Y)$ there is trivial by normality and solvability. But $[L_i,L_j]\le\operatorname{rad}(Y)$ for distinct indices by [K §2](Kernel.md#2-input-and-two-bounds). On a common coordinate this would say the whole nonabelian simple group commutes with itself.

Now choose an element of $\overline T$ supported just on a selected coordinate of $\overline L$, nonidentity there. This exists since the intersection of a Sylow subgroup with the normal socle is Sylow there, a product of full Sylow groups. The selected factor has even order by [I, Theorem 11.1](../../OddOrder/11-conclusion.tex#L9). A lift in $T$ takes $\overline L$ to a subgroup with the same support, hence to itself. If the support had at least two coordinates, conjugation by this element would be the identity on a second coordinate, and therefore on the whole diagonal by injectivity of that projection. But the chosen nonidentity coordinate cannot centralize the entire corresponding simple group. Thus the support has size one.

So $L$ lies in the preimage of this factor and, by perfectness, in the terminal derived group $K$ of that preimage. This is the required c-component. The second comparison gives equality. All $H$-conjugates are then $T$-conjugates by A1, and their join is $Y$, proving normality. $\square$

**Corollary C4.** If $L$ maximizes $(s(L),|L|)$ over **all** local c-components, then
$$
                  M=N_G(O_2(Y))
$$
is the unique maximal local over $X$.

Indeed each c-component of a group $H\in\mathcal H$ over $X$ is a local c-component by A §2. Thus $Y\triangleleft H$ by C3. In particular $O_2(Y)=Q\cap Y$ is nontrivial since $Y\triangleleft X$ and $X$ has characteristic two. Otherwise $Y$ would centralize $Q$ and lie in $Q$. All those $H$ lie in the displayed normalizer, itself in $\mathcal H$.

There is also a version involving only components moving $Z$. Suppose $L$ is chosen maximal by the same pair among these components and $X$ is reduced. Then for each $H\in\mathcal H$ over $X$ one has
$$
                      Y\triangleleft H^*=N_H(C_T(V_H)).
$$
In fact $X\le H^*$ by A2 and every c-component of $H^*$ moves $Z$ by A3. This gives C3 at $H^*$. This version is conditional on both maximality and reducedness for the same $L$. The minimization in K or C2 does not independently give this simultaneous choice.

## 3. The generated subgroup

Use the [generation theorem](../Generation/Escape.md) under its inputs for the current domain. Let $\mathcal R$ be the family of inclusion-maximal reduced subgroups of $\mathcal H$. Then
$$
             G=\langle C_G(Z),\, X\ (X\in\mathcal R)\rangle .
 \tag{C2}
$$
In fact every member of $\mathcal H$ is a product of its reduced subgroup and its kernel on $V_H$ by A2, and this kernel is contained in $C_G(Z)$. The generation theorem supplies precisely enough such members. For each $X\in\mathcal R$, taking $P=C_T(V_X)$ gives
$$
       X=N_G(P),\qquad N_G(V_X)\text{ is the unique maximal local over }X .
$$
The proof in A4 works for an inclusion-maximal reduced subgroup without requiring nonsolvability, since A2 forces $H^*=X$ for every $H\ge X$ in $\mathcal H$. The possibility $X=T$ in this statement would imply no larger reduced subgroup and is excluded by (C2) and simplicity.

The same proof allows one to start (C2) with any fixed reduced nonsolvable subgroup and extend it to an element of $\mathcal R$. A different selection maximizing $s(L)$ in C3 need not agree with that choice. These conclusions are independent of (O) except for C3 and its corollary.

## 4. Finite transfer and scope

All selections in C1–C4 are made on the finite lists of subgroup masks, factor projections, normalizers, automorphisms and conjugacy classes in the tables. The radical identities, perfectness tests, fixed-space filtration and composition factors are checked by strict chains of length at most the initial order. In C2 the new simple factor is read on a quotient by a solvable kernel, so transporting the old answer uses the quotient isomorphism as in K §5 or the supplied answer on that section of a proper subgroup. The order test (O) is used only with those supplied witnesses and after the actor size comparison. Semisimplicity of the full action on $F$ is never assumed. The finite bounds and arithmetic of K §6 and A §6 apply. The proof of (C2) as a generation statement needs the earlier arithmetic inputs of the generation theorem.

The results supply actual module and overgroup restrictions before ambient identification. They do not assert an identification of a completion, or that one local subgroup always generates $G$ with any given second local.
