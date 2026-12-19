# The sign-fixed four is normal in the entire central involution centralizer

**Theorem C.** Under [Theorem M](Moving.md) with the additional equality description of [T17, Primitive (R1)](../T17/Primitive.md),
$$
                             C=N_G(U).
$$
In particular $V\le O_2(C)$ by [Pairs, (8)–(9)](Pairs.md), since $X=\langle V^C\rangle$ is elementary abelian. For every conjugate $y$ of $z$ there is a canonical pair of conjugates of $u_1$ with product $y$, namely the two elements of $U_y-\langle y\rangle$ where $U_{z^g}=U^g$. The pair is well defined and equivariant. No uniqueness among *all* factorizations of an involution is asserted.

In fact $N_G(U)\le C$ by [Flags, §1](Flags.md). Suppose $C$ does not preserve $U$. This time choose $H$ **minimal moving $U$**, so
$$
 T\le H\le C,\quad H\nleq N_G(U),\qquad I=N_H(U),\quad Q=O_2(H).
$$
Then $I$ is the unique maximal subgroup of $H$ over $T$. Its core meets $T$ in $Q$ by the Sylow argument of [Pairs, §4](Pairs.md). The input (R1) applies to $H/Q$ just as in Moving, §1. It uses the primitive quotient with point stabilizer $I$ and the same odd-rank and indexed proper-section hypotheses on $H$. The stabilizer $M\cap H$ of $V$ lies in $I$ by the action through $\Delta$, but we must allow proper containment. Thus several translates of $V$ may give the same translate of $U$.

## 1. If $V\le Q$

All translates $V^h$ commute by Pairs, §3. The proof that $H=T C_H(\Omega_1 Z(Q))$ in Pairs, §4 uses only the stated core and maximality properties and applies here. Hence $\rho(Q)$ contains a plane interchange, since otherwise $U\le\Omega_1 Z(Q)$ and $H$ normalizes $U$.

Use the notation and inequalities (12) and (R) of Moving, §1, indexing flags by the translates of $V$. Distinct marks $u_x$ are no longer required. The moving-factor argument works as written for $X/X_1,Y/Z$ and in the dihedral and cyclic cases $X_1/Y$. In the latter cases $a_x+Y$ determines the mark $u_x$ by $[a_x,Q]Z=U_x$. Thus different marks still give different cosets. The argument for existence of a largest elementary $A$ with $a>0$ also works, since $H$ moves $U$ and escapes $M$.

For the dihedral and cyclic images all dimension comparisons in Moving, §3 up to and including equality remain valid. They show that every active **mark** is fixed by $A$. Indeed a nonzero $f_x$ determines $a_x+Y$ and hence the mark, while a nonzero $\lambda_{xi}$ in the other case determines the mark directly. The actors in $A$ preserve the forms through transport since they centralize $B_*$.

Put $D$ equal to the span of the inactive $V_x$. It is $A$-invariant in $C_X(B_*)$. Since all the active marks are fixed, $D\cap Y$ maps onto $Y/Z$ modulo its fixed space. Therefore
$$
                     d_{D\cap Y}(A)\ge d_{Y/Z}(A)\ge a.
$$
At least one inactive mark moves, since the marks span $Y/Z$. Its $a_x$ belongs to $D$ and moves modulo $Y$, so $d_D(A)>a$. Now $d_X(A)\ge d_X(B_*)+d_D(A)> b+a$, contrary to (12).

For $\Pi$, use Moving, §4 through (13) and the projected tensors $w_x\otimes f$. Use the simple graph of **distinct** unordered endpoint pairs, with the same mark on indistinguishable edges since the mark is the sum of the endpoints. It is vertex-transitive. A vertex $p$ with $f_p\ne0$ has a unique neighbor. Indeed all incident edges have the same $w_x$. If this is a mark then the other endpoint is $p+w_x$. If it is an endpoint then it is the other endpoint, since $f_{w_x}=0$. As before such a vertex exists and every vertex has valency one. The inactive marks are fixed by (13), and on each active flag $A$ fixes $w_x$ by quadraticity. If $w_x$ is a mark we are done with that flag. If it is an endpoint, its only neighbor is fixed too, fixing the mark. Thus $A$ centralizes $Y/Z$, contrary to (R). This completes the case $V\le Q$.

## 2. The alternating form in the other case

Suppose $V\nleq Q$. [Kernel K2](Kernel.md) and the beginning of Flags, §§1–2 hold for the present $H$. We have $A=V\cap Q=B$, $L=\langle A^H\rangle\le Q$, $[L,Q]\le Z$ and $\rho(L)=\Pi$. On $D=L/Z$ use the alternating commutator form $\beta$. Each translate of $A/Z$ is a plane with one mark $p$ from $U/Z$ and two endpoints $a,a+p$. Marks cannot be endpoints by the fusion distinction. Write
$$
 r(p,a)(v)=v+\beta(v,p)a+\beta(v,a)p.
$$
By (3) of Flags the translates of $VQ/Q$ induce precisely these involutions, of rank two for their displacements. Their normal closure $R$ in $\bar H=H/Q$ acts faithfully on $D$ by the series test in Flags. It also acts faithfully on
$$
                        W=D/\operatorname{rad}\beta .
$$
Indeed every generator fixes the radical pointwise. The kernel on $W$ inside $R$ would be an elementary abelian normal subgroup of $\bar H$ by addition of displacements into that radical. But $O_2(\bar H)=1$. Each flag plane projects injectively to $W$ since its two defining functionals are independent by displacement rank two. Thus the induced involutions on $W$ retain rank two.

We record the part of the pairing rule which uses no uniqueness of flags. If two planes have an invertible cross pairing matrix, their marks $p,q$ are perpendicular. Indeed on their four-dimensional sum the displacements of one involution on the other plane are mutually inverse isomorphisms. With $J$ the binary exchange matrix and $B_*$ the cross matrix the composite is $J B_* J B_*^{\mathsf{tr}}=1$, or the transposed variant. Applying the second and then the first involution transports the initial plane to the second by the displacement of the second on the first. Fusion therefore transports the mark $p$ to $q$. The formula for $r(q,b)$ gives $\beta(p,(r(q,b)-1)p)=0$, proving the assertion on the original space.

For a fixed mark $p$ the planes through it are mutually orthogonal under $\beta$. Indeed all corresponding translates of $V$ are conjugate by the stabilizer of the mark, a conjugate of $I\le N_G(U)$. Their commutation follows from Pairs, (9). Let $E_p$ be the span in $W$ of their images, also denoting projected vectors by the same letters. Thus $E_p$ is totally isotropic and contains $p$. We obtain an elementary subgroup
$$
            A_p=\{r(p,a): a\in E_p\}\le R,\qquad
                     m=\log_2|A_p|=\dim E_p-1.
$$
Indeed the displacements multiply by addition in $a$, with kernel exactly $\langle p\rangle$ by nonsingularity on $W$. The integer $m\ge1$ is the same at every mark. A coincidence of projected marks does not change this definition, which is indexed using the original marks in $D$.

## 3. Bounding the number of planes at one mark

Suppose first that all marks are mutually perpendicular. Their span $Y$ in $D$ has a moving factor, since otherwise $O^2(H)$ fixes it while $T$ fixes the initial mark. Every element of $A_p$ acts on $Y$ with displacement in the line of the original $p$, by the formula on the original space. Hence on a moving irreducible factor $Y_0$ it has rank at most one and the common fixed codimension is at most $m$, using a basis of $A_p$. The elementary group may be conjugated into $\bar T$ for the use of (R1). There must be equality $d_{Y_0}(A_p)=m$, and $A_p$ acts faithfully by the core test. If $m\ge2$ this is impossible, since in each equality case the acting group contains an element of rank $m$ on that factor. For separate signs take their product. For a natural coordinate any nontrivial translation in each acting coordinate suffices. For the deleted five-letter module the sum of the displacement lines on disjoint pairs has dimension the number of pairs, since the pair indicators are independent and the remaining letter permits the even-weight condition. This proves $m=1$ in the first case.

Otherwise choose marks $p,q$ with $\beta(p,q)=1$ and put
$$
                 E=E_p\cap q^\perp,\qquad F=E_q\cap p^\perp .
$$
Both have dimension $m$, and $E$ is perpendicular to $F$. In fact subtract the suitable multiples of $p,q$ from the flag endpoints to get respective generators of $E,F$. If two such generators pair nontrivially, the cross matrix on the flag planes in these bases is the identity. This violates the perpendicular-mark conclusion of §2.

For $a\in E,\ b\in F$, multiplication of the two displacement formulas gives
$$
                         [r(p,a),r(q,b)]=r(a,b).
$$
For example conjugating the second by the first replaces $q$ by $q+a$ and fixes $b$. The resulting products at $b$ add their parameters. All $r(a,b)$ obtained this way commute with $A_p$ and with each other, since
$$
                        D_0=\langle p,E,F\rangle
$$
is totally isotropic. Let $A_0$ be the elementary group generated by these commutators and $A_p$, and put $k=\dim(E\cap F)$. Its rank and a bound on its common fixed codimension are
$$
       r=m+m^2-k(k+1)/2,\qquad d_W(A_0)\le 1+2m-k .
$$
To verify the rank, the displacement $r(a,b)-1$ represents $a\wedge b$ in $\bigwedge^2 D_0$. This identification is injective since one can evaluate on vectors dual to any basis of $D_0$ by the nonsingularity on $W$. Extend a basis of $E\cap F$ separately to $E,F$, then adjoin $p$ which pairs to one with $q$ while $E+F$ is perpendicular to $q$. The cross wedges give $m^2$ ordered choices with $k$ zero diagonals and $\binom{k}{2}$ repetitions. The $m$ wedges involving $p$ are independent of those. The codimension bound follows since $D_0^\perp$ is fixed.

The action on $W$ has a moving factor since a nontrivial normal closure of the indicated involutions cannot act as a $2$-group alone. More explicitly, if the image of $\bar H$ were a $2$-group, the image of $R$ would be a $2$-group and $R$ would be one by faithfulness, contrary to $O_2(\bar H)=1$. Apply (R1) to any moving factor. Hence
$$
                     m(m-1)-k(k-1)/2\le1.
$$
As $0\le k\le m$ this leaves $m=1$ or $m=k=2$. In the latter case $D_0$ has dimension three and $r=3$. Equality on a moving factor forces some element of $A_0$ to have displacement rank three on that factor, as in the preceding case. But each displacement on $W$ is a three-by-three alternating matrix on the dual coordinates of $D_0$, followed by inclusion of $D_0$ into $W$. Such a matrix is singular, an immediate determinant calculation. This rules out the latter case.

## 4. Return to the graph calculation

We have $m=1$. The flags with a common mark therefore have exactly the same involution in the faithful action of $R$ on $W$. They have the same involution on $D$ and hence the same plane there by its image of displacement. Conversely each plane determines its mark by fusion. Thus the original marks, distinct planes and involutions are equinumerous with stabilizer $I$ at the initial one. This action is primitive by the maximality of $I$.

Now [Flags, §§3–5](Flags.md) and [Geometry](Geometry.md) apply using the distinct planes as labels. Those arguments use the common stabilizer of marks, planes and involutions and the transport of the two endpoints. They do not require that every member of $I$ preserve the initial $V$. They give precisely $21$ planes and
$$
                    |\bar H|=2|\mathrm{GL}_3(2)|=336,\qquad
                              |\bar T|=16 .
$$
Therefore $|I/Q|=16$ and $I=T$. Since $T\le M\cap H\le I$, the group $H$ is already minimal escaping from $M$. This contradicts [Theorem F](Transfer.md) and proves Theorem C.

All the new spaces and maps are on the original section $L/Z$, its quotients and exterior squares. For a group of order $n$ their dimensions are bounded by $n^2$. Forming the elementary groups only requires subgroup generation in the given quotient, and checking ranks and alternating identities uses bounded binary operations. The (R1) input has exactly the primitive and indexed hypotheses stated at the beginning. The argument is uniform for $I\Sigma_1$ on the same group table and introduces no additional recognition theorem.
