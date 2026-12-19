# The same obstruction in each involution centralizer

Here is a strengthening of the local lifting step in [Components in involution centralizers](section.tex). It also applies before deciding whether the group is unbalanced. Write $O(X)=O_{2'}(X)$, let $L_2(X)$ be the join of the $2$-components, and put
$$
 B(X)=[L_2(X),O(X)].
$$
Take $G$ nonabelian simple with the proper-section condition $K_C(G)$. No catalogue witness for $G$ is required. For $1\ne Q\le P$ with $P$ a $2$-subgroup of $G$ one has
$$
 B(N_G(P))=B(C_G(P))\le B(C_G(Q))=B(N_G(Q)).
 \tag{1}
$$
The inclusions concern the actual subgroups of $G$. In particular the obstruction at $P$ lies simultaneously in $B(C_G(z))$ for **every** involution $z\in P$, including noncentral involutions of $P$.

## Proof

Put $N=N_G(P)$ and $C=C_G(P)$. Since $C\triangleleft N$ we have $O(C)\le O(N)$, while $[O(N),P]\le O(N)\cap P=1$ gives the reverse inclusion. Also $L_2(C)\le L_2(N)$ by normal inclusion and $L_2(N)\le L_2(C)$ by the component centralizer lemma for the normal $2$-subgroup $P$ of $N$. Indeed the image of $P$ in $N/O(N)$ lies in the normal $2$-core, so the components there centralize it. The commutators upstairs then lie in $P\cap O(N)=1$. This last implication in `LocalAnalysis/ComponentClassification/LBalanceAssemblyCentralizers` 150–163 is independent of a catalogue or Schreier assumption on $G$.

For normal inclusion in general, $D\triangleleft Y$ gives $O(D)=D\cap O(Y)$. Thus a component of $D/O(D)$ remains a component inside $Y/O(Y)$ by subnormality. A minimal subnormal lift in $D$ stays minimal since a smaller candidate inside it subnormal in $Y$ is subnormal in $D$ by intersection. If $Y/D$ is a $2$-group, every $2$-component of $Y$ lies in $D$ by perfection, and the converse transfer follows by restricting the subnormal chains. In that case $L_2(D)=L_2(Y)$.

Choose a chain from $Q$ to $P$ of successive index-two inclusions. Such a chain exists by normalizer growth inside $P$ and choice of an involution in the nontrivial normalizer quotient. At a step $Q_0<Q_1=\langle Q_0,x\rangle$ set
$$
 Y=C_G(Q_0),\qquad T=Y\langle x\rangle,\qquad D=C_G(Q_1)=C_Y(x).
$$
Here $T\le N_G(Q_0)<G$ because $Q_0\ne1$ is a proper subgroup of the simple group. Therefore **all** nonabelian simple sections of $T$ and of $T/O(T)$, with full numerator allowed, have the requisite witnesses. This is where the restriction $Q\ne1$ matters. Both $T/Y$ and $C_T(x)/D$ are cyclic $2$-groups. In particular $O(T)=O(Y)$, and by the preceding paragraph and the layer balance lemma applied in $T$,
$$
 J=L_2(D)=L_2(C_T(x))\le L_2(T)=L_2(Y).
$$

Use bars for reduction modulo $O(T)$. The map $C_T(x)\to C_{\bar T}(\bar x)$ is onto by Sylow conjugacy in $O(T)\langle x\rangle$ and injectivity on $\langle x\rangle$. Its kernel is odd. Under an odd-kernel surjection $A\to A'$ the odd core maps onto the odd core, and the image of each $2$-component remains a $2$-component. Indeed the quotients by the two odd cores are identified, and any smaller subnormal image lift would pull back, by intersection with the original lift, to a smaller subnormal lift there. Thus
$$
 \bar J\le L_2(C_{\bar T}(\bar x)),\qquad
 \overline{O(D)}\le O(C_{\bar T}(\bar x)).
$$
Since $O(\bar T)=1$, these groups commute by `Milestones/CL_LIT_Gorenstein_Walter_L_balance` 11–19 in $\bar T$ at $\langle\bar x\rangle$. The normalizer clause applies to the centralizer by the equalities at the start of the proof. It follows that $[J,O(D)]\le O(Y)$.

The extra step preserving **the subgroup** is to reduce in $Y/B(Y)$. There $[J,O(D),J]=1$ by the two inclusions just obtained. The three-subgroup lemma and $J=J'$ give $[J,O(D)]=1$ in this quotient. Hence $B(D)\le B(Y)$ on the original labels. Iteration proves (1). All the choices use subgroup masks and a chain of length at most $\log_2 |P|$. The only balance inputs are on the proper sections just identified, with [the element and commutation arguments](Balance.md) independent of recognition on $G$.

## Consequences for the component split

For any finite $X$, $B(X)=1$ if and only if each $2$-component is an ordinary component. For the forward direction a minimal subnormal lift $J$ is perfect since its derived subgroup maps onto the same perfect quotient. Then $J\cap O(X)\le Z(J)$, so the lift is quasisimple. Indeed an element central modulo this central kernel has central displacement on $J$, trivial by perfection. Conversely each ordinary component centralizes the normal soluble odd core by the component lemma. The minimal lift here agrees with `Assembly/ComponentTypeDefs` 14–17, since equality of images modulo $O(X)$ means equality after adjoining $O(X)$.

Consequently even the full `LocalBProperty` at lines 19–21 follows once $B(C_G(z))=1$ at all involutions. After the unbalanced exit $O(C_G(z))=1$ supplies this immediately. Thus one can retain the original input for arbitrary normalizers at the selector without transferring a general local B theorem on arbitrary groups. Before that exit, a single involution $z\in P$ with $B(C_G(z))=1$ suffices for local B at $N_G(P)$.

The conclusion gives no vanishing assertion for $O(C_G(z))$ in the reverse direction. For example in $A_7$ all involutions are double transpositions. Their centralizers are subgroups of a product of a dihedral group of order eight and $S_3$, hence soluble. They contain the normal group of order three on the spare letters. Thus $B(C_G(z))=1$ for all $z$ while the odd cores are nontrivial. In particular the bound in [the cyclic Sylow case](../T15/section.tex) and the crossing estimate in [the four-group case](../T09/section.tex) still use the actual vanishing after the unbalanced exit.
