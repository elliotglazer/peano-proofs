# A strongly closed central subgroup with several moving spaces

## 1. The reduction

Use [ClosedCoordinates §§1–5](ClosedCoordinates.md), including its inductive hypothesis on proper simple sections. Take $A$ minimal nonzero, so its automizer $L=N_G(A)/C_G(A)$ is odd and irreducible. We prove the following two assertions.

1. If $\dim A\ge4$, then for every $a\in A^\#$ there is **no moving component** in $X_a$.
2. Whenever there is no moving component at any $a\in A^\#$ and $\dim A\ge3$, there is a proper subgroup $M$ containing all $H_a$ and $N_G(A)$ with $A O(M)\triangleleft M$.

We prove the second assertion first. By (3) of ClosedCoordinates, $A\le O_2(X_a)$ and hence $A\triangleleft X_a$ by strong closure. Thus $H_a=U_a N_{H_a}(A)$ by Sylow adjustment over $U_a$. Moreover
$$
                        C_{U_a}(b)\le U_b                      \tag{1}
$$
by ClosedCoordinates §5. For any family of odd $A$-invariant subgroups $Y_a\le H_a$ satisfying (1) in place of $U_a$, the odd completion theorem [OddSpan](../../B4/OddSpan.md) gives
$$
 W=\langle Y_a:a\in A^\#\rangle\text{ odd},\qquad
 C_W(a)=Y_a,\qquad
 W=\langle Y_b:b\in B^\#\rangle\quad(\dim B\ge2,\ B\le A).       \tag{2}
$$
Indeed four-group generation gives the last equality directly by (1), and one eight through the desired point gives the other assertions.

Apply (2) to $Y_a=U_a$. The group $M=W N_G(A)$ is a subgroup since $N_G(A)$ preserves the family, contains every $H_a$, and has $A W$ normal. Thus $A O(M)$ is normal. The subgroup is proper since $G$ is simple, $W$ is odd and $N_G(A)$ is proper. We shall also use this argument if the completion of the three values on a four is obtained separately.

## 2. The moving spaces at rank at least four

Suppose $\dim A\ge4$ and some $X_a$ has a moving component. List the pairs $(V,B)$ of (2) in ClosedCoordinates over all such points. Each pair has a rotating element of $L$, has $\dim V\ge2$, and has its defining point in $B^\#$. Order the pairs by enlarging $V$ and shrinking $B$. For a maximal pair $(V,B)$ the component occurs with this same pair at every $b\in B^\#$. Indeed its full component is retained in the common centralizer by ClosedCoordinates §5. The other description cannot supply it as an internal rank-three factor, since that would strictly enlarge $V$ and shrink $B$. The component at each such point is unique, since different moving spaces at one point are disjoint. The identifications of these groups agree around triples by the same section.

The rotations of distinct maximal pairs commute. Otherwise [AbelianFusion §§1–4](../lifting/AbelianFusion.md) puts their common fixed space in codimension three. At any nonzero point of this space both components occur. At one point the moving spaces of different pairs are each in the other's fixed space, and the rotations therefore commute, a contradiction. Applying also its commuting assertion gives
$$
       A=A_0\oplus\bigoplus_{V\in\mathcal V} V,\qquad
       B_V=A_0\oplus\bigoplus_{T\ne V} T,\qquad A_0=\bigcap_V B_V .
                                                                  \tag{3}
$$
Here $\mathcal V$ indexes the maximal pairs. Indeed the coordinate projections onto the indicated $V$ along $B_V$ have pairwise zero products and their common kernel is $A_0$. The automizer permutes the pairs. Thus $A_0=0$ and transitivity on the summands follows by irreducibility. Since each $B_V$ is nontrivial and $L$ is odd, there are **at least three summands**. In particular any two of their complementary spaces have a common four.

Write $J_{V,b}$ for the simple component with maximal pair $(V,B_V)$ at $b\in B_V^\#$, and $J_V$ for the abstract group specified by the simultaneous identifications. Write $x_V$ for the $V$ component of $x$ in (3). The entire moving list at $x$ is as follows.

* A full $J_{V,x}$ for each $x_V=1$.
* For each $V$ of nonsoluble rank-three type with $x_V\ne1$, the internal projective factor of $C_{J_V}(x_V)$, with pair consisting of its Sylow four and $B_V\langle x_V\rangle$.

To prove this, take a nonmaximal pair at $x$ below $(V,B_V)$. Then $x_V\ne1$ by disjointness at $x$. Compare with $b\in B_V^\#$, which lies in the fixed space of the smaller pair. At $b$ the retained pair can only come from $J_{V,b}$ since the others have disjoint moving spaces. ClosedCoordinates §5 gives the second alternative above. Conversely such an internal factor is retained when comparing $b$ with $x$. The only possible larger pair over its plane in this list would be the full pair on $V$, which does not occur at $x$. Thus the internal factor itself occurs at $x$. This also shows that the abstract groups $J_V$ are all isomorphic, by transporting the full components under $N_G(A)$.

## 3. Removing the odd images

Define $\mathcal T$ as the set of $V$ for which $J_V$ is a projective line at odd parameter greater than five with a Sylow four. By transitivity this set is either empty or all of $\mathcal V$. We record how the kernel construction of [AbelianSylow §§2–4](../lifting/AbelianSylow.md) applies even when $P$ is nonabelian.

For $x,b\in A^\#$ the image of $C_{U_x}(b)$ in $X_b$ centralizes its normal two-subgroup and all nonmoving components. By ClosedCoordinates §5 it also centralizes all moving components except possibly full members of $\mathcal T$ and internal plane factors. For an internal plane factor at $b$ below $V$, take $c\in B_V^\#$. This $c$ centralizes the factor in $X_b$. Thus the action of $C_{U_x}(b)$ there is already supplied by $C_{U_x}(b,c)$, by parity in the invariant odd fibers of that action. At $c$ the latter group centralizes $J_{V,c}$ in the quotient. Therefore it centralizes the retained internal factor in the common comparison, proving triviality of the action at $b$ as well.

For $V\in\mathcal T$ and $b\in B_V^\#$ use the conjugation homomorphism on $J_{V,b}$, taking left actions:
$$
            f_{x,V,b}: C_{U_x}(b)\longrightarrow
                                     \operatorname{Aut}(J_V).
$$
This map is trivial if $x_V=1$ by pointwise fixation of the full component by $x$. It is equivariant for $A$ acting by the $V$-coordinate on the target, and agrees for two choices $b,c$ on $C_{U_x}(b,c)$ by the common comparison. It therefore has a unique simultaneous extension
$$
                   f_{x,V}: U_x\longrightarrow
                                   \operatorname{Aut}(J_V).       \tag{4}
$$
Here are details for the extension. With $B=B_V$, the common map on $C_{U_x}(B)$ kills $C_{[U_x,B]}(B)$ by the hyperplane identity of [WeakBalance (1)](../lifting/WeakBalance.md). Indeed each hyperplane contains some nonidentity $b$ and the map on $C_{U_x}(b)$ kills its commutator with $B$. Thus it factors through $U_x/[U_x,B]$ by fixed lifting on the odd group. The same decomposition in $C_{U_x}(b)$ proves agreement there, and four-group generation proves uniqueness.

We will use the following direct normalizer consequence. An element of $H_x$ fixing just one $b\in B_V^\#$ and preserving $J_{V,b}$ there normalizes $\ker f_{x,V}$. It preserves every value of (4) if it acts trivially on $J_{V,b}$. This follows on $C_{U_x}(b)$ by the definition and on the other factor of $U_x=[U_x,b]C_{U_x}(b)$ because $[U_x,b]$ is in the kernel.

Put $Y_x=\bigcap_{V\in\mathcal T}\ker f_{x,V}$, with $Y_x=U_x$ in the empty case. Now $C_{Y_x}(b)\le U_b$ by the triviality of all actions just checked and self-centralization of $O_2(X_b)E(X_b)$. In fact $C_{Y_x}(b)\le Y_b$. For each $V\in\mathcal T$ use generation by its fixed groups at the elements of a four in $B_V$. There the values of (4) at $x$ and $b$ coincide since both are the action on the same full component. This proves (1) for the $Y_x$, giving $W$ as in (2). The construction is $N_G(A)$-invariant.

## 4. The first normalizer

If $W\ne1$, let $M=N_G(W)$. We have
$$
                          C_G(B_T)\le M\quad(T\in\mathcal V).   \tag{5}
$$
Indeed it suffices to preserve $Y_b$ for $b\in B_T^\#$ by (2). At such $b$ the coordinate $T$ is trivial if present. For each other coordinate $V\in\mathcal T$ fix $c\in(B_T\cap B_V)^\#$. Every element of $C_G(B_T)$ fixes $c$ and also $V$ pointwise, hence preserves $J_{V,c}$ by the uniqueness of its moving space at $c$. To justify the last assertion even without pointwise fixation of the rest of $A$, at $c$ the conjugate component contains the entire noncentral $V$ of the simple component $J_{V,c}$. Distinct components cannot do so since they commute. Apply the normalizer consequence of (4).

For each $x$ we have
$$
       U_x=\langle Y_x,\ C_{U_x}(B_V):V\in\mathcal V\rangle.   \tag{6}
$$
In the empty case of §3 this is immediate. Otherwise embed $U_x/Y_x$ in the product of the targets of (4). The $A$-fixed part lifts to $C_{U_x}(A)$. The commutator with $A$ is generated by displacements with the individual summands in (3). Each such displacement has only the corresponding coordinate possibly nonidentity, and thus is fixed by $B_V$ for that summand $V$. Lift through the invariant odd fibers to $C_{U_x}(B_V)$. This proves (6) by the fixed-point decomposition. In particular $U_x\le M$.

The normalizer $N_{X_x}(A)$ is supplied by $N_{H_x}(A)$ by adjustment through the odd kernel. Every moving component at $x$ centralizes one $B_T$ in $X_x$ by §2 and hence is supplied by $C_G(B_T)\cap H_x$ by simultaneous fixed lifting. Equations (3) of ClosedCoordinates and (5)–(6) therefore give $H_x\le M$ at every point. Since $N_G(A)\le M$, §6 of ClosedCoordinates makes $L$ transitive on $A^\#$. But the nonzero vectors on individual summands in (3) give an invariant proper nonempty set. This proves $W=1$.

## 5. The second normalizer

Now (4) jointly detects every $U_x$. For each $V$ there is one canonical lift $K_V$ in $C_G(B_V)$ over the full components $J_{V,b}$ for $b\in B_V^\#$. Indeed $C_G(B_V)$ maps onto $C_{X_b}(B_V)$ with odd kernel, and the full $J_{V,b}$ remains a component after this restriction and removal of the odd core. It is subnormal and simple, so centralizes that core. The simultaneous identifications of §2 show that these are the same component of $C_G(B_V)/O(C_G(B_V))$. Taking the terminal derived lift gives the same $K_V$ projecting onto the indicated simple group at every $b$. This construction selects just the required component. The other components centralized by $A$ may be nonsoluble.

We have
$$
                         [K_V,U_b]=1\quad(b\in B_V^\#).
$$
Indeed the coordinate $V$ of (4) is trivial at $b$ if present. For another $T$ use $c\in(B_V\cap B_T)^\#$ as in (5). At $c$ the image of $K_V$ is $J_{V,c}$, which centralizes $J_{T,c}$. The normalizer consequence of (4) proves constancy of all remaining coordinates under $K_V$. Since $Y_b=1$ the assertion follows. In particular $K_V$ is quasisimple with odd central kernel and is the terminal derived group over $J_{V,b}$ in $H_b$, since that preimage is $K_V U_b$.

For two distinct summands choose $b$ in their common complement, $b\ne1$. The corresponding $K_V,K_T$ normalize each other by the preceding terminal derived description, and commute modulo $U_b$. Their commutators are central in both, so the groups commute by perfectness. Thus the normalizer $M$ of their full product is proper. Otherwise this product is $G$, with two distinct nontrivial commuting normal factors in a nonabelian simple group.

The normalizer contains $N_G(A)$ by construction. It also contains each $C_G(B_V)$. To see this, an element of this centralizer preserves $K_T$ for $T\ne V$ by the preceding argument at $b\in(B_V\cap B_T)^\#$, since it fixes $T$ pointwise and preserves $J_{T,b}$. For $K_V$ itself use a point $b\in B_V^\#$. The centralizer of $B_V$ in $X_b$ may have other components, so we justify preservation separately. An element of $C_G(B_V)$ need not normalize $A$, but its conjugation on the image of $A$ in $X_b$ can be adjusted inside $C_{X_b}(B_V)$ as follows. The two subgroups $A,A^g$ for such an element $g$ lie in $O_2(X_b) E(X_b)$ by ClosedCoordinates (3) and centralize $B_V$. Intersect this normal product with $C_{X_b}(B_V)$. The group $A$ is central in a Sylow subgroup of the intersection, and is strongly closed. Thus inside the intersection we can match $A^g$ to $A$. The intersection normalizes $J_{V,b}$ since $O_2(X_b)$ and every component do. The adjusted action on $A$ preserves $B_V$ pointwise and has odd order on $A$. More directly, such a normalizing action permutes the full component pairs at $b$ and must preserve the only one whose moving space is not contained in $B_V$, namely $V$. Thus $g$ preserves $J_{V,b}$, as required.

Alternatively the last assertion follows by the Frattini argument applied to the full group of §2 at $b$. The adjustment inside the normal product is given to account explicitly for components not seen by $A$.

With $W=1$, equation (6) and the same generation of $H_x$ as in §4 now put every $H_x$ in this proper normalizer. This repeats the impossible transitivity conclusion. Hence the moving list in rank at least four must be empty, completing the proof of §1.

All the comparisons of components and odd kernels are performed on subgroups and images of the original table, with the elementary-space splittings bounded by its binary length. The sole completion argument is (2), with the explicit rank-three input there. The fixed-group identity uses the bounded odd-group induction of WeakBalance. The proof requires no assertion about completion at rank two.
