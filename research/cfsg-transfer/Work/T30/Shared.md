# Shared centres and a projected rank-one occurrence

## 1. Statement

Use [Z1](Centres.md) with a largest-order cover type $M$ of a fixed maximum simple quotient type $S$. Select all copies of $M$. Assume $M$ has a unique central involution $c$ and a noncentral involution. We use two tests on $M$, both checked in [SharedTests](SharedTests.md) for the double alternating groups and for the odd classical ranges of [Z2](CentreTests.md).

**(B)** Let a four $F$ act on $M$, allowing a kernel. Let $v$ be an automorphism of order dividing two commuting with the action of $F$. Then
$$
           [C_M(f),v]\le O(C_M(f))\quad(f\in F^\#)
                    \quad\Longrightarrow\quad v=1 .
$$

**(N)** Each automorphism $s$ of order dividing two has a noncentral involution in $C_M(s)$, or satisfies the following exception. It is outer and there is a quasisimple subnormal subgroup $J$ of $C_M(s)$ with $c\in J$, $Z(J)=\langle c\rangle$ and soluble centralizer of its image in $\operatorname{Aut}(S)$.

Here $\operatorname{Aut}(M)$ acts faithfully on $S$ by central displacement, and $J$ projects to a nonabelian simple subgroup of $S$ in the exception. Test (B) implies (A) of Z1 by taking $v$ to be each member of the four in turn. Use T05, the local support and single-edge comparisons of [T08 P](../T08/01-ProjectedSelection.md), and [T08 C](../T08/04-Singleton.md).

**Z4.** There is at most one selected component in any $X_t$. There is an occurrence $M_t\triangleleft X_t$ with
$$
                       r_2(C_{X_t}(M_t))=1 .
$$
The conclusion imposes no prior restrictions on the odd kernels. In fact $\bar t_t$ must be the centre involution of $M_t$ at the last occurrence.

## 2. The displacement at an intermediate involution

By Z1, whenever $X_a$ has a selected component, all such components have the same centre involution, central in $X_a$. If $b$ is an involution commuting with $a$ and centralizing one such component on projection, transport to $b$ is single. Indeed the two supporting components in a paired transport would have to be selected and intersect trivially by [P §2](../T08/01-ProjectedSelection.md), which contradicts Z1. Thus if $z$ lifts the centre at $a$ and commutes with $b$, $\bar z_b$ is the centre at $b$, by (P1) and the odd index of the perfect restriction in the common preimage. In particular this works for $b=z$.

Call $z$ an anchor if $\bar z_z$ is the centre of a selected component at $z$. Every centre lift above is an anchor. For distinct commuting anchors $z,x$, the image of $z$ cannot centralize a selected component at $x$. Otherwise both $x,z$ would give the selected centre at $z$, impossible on their common four. The same holds with the roles reversed.

Suppose a four $F$ centralizes $x$ and $z$, and $\bar z_f$ is central in $X_f$ for every $f\in F^\#$. For an $F$- and $z$-invariant product $L$ of selected components of $X_x$,
$$
                 [C_L(f),z]\le O(C_L(f))
                                   \qquad(f\in F^\#).           \tag{2}
$$
To justify this, $C_{X_x}(\bar f_x)$ is covered by $H_x\cap H_f$ by odd lifting. Its commutators with $z$ come from $U_f\cap H_x$ since $\bar z_f$ is central in $X_f$. This is a normal odd subgroup of $H_x\cap H_f$. Its image intersects $C_L(f)$ in a normal odd subgroup of the latter. If $x=f$ this argument just says $\bar z_x$ is central.

**Z5.** If $L$ is nonempty under these hypotheses, $z$ centralizes an individual selected component of $L$ in projection.

First $z$ cannot interchange two factors $D,D^z$ of $L$. If any $f\in F^\#$ moves $D$, the fixed diagonal on $D,D^f$ is a component of $C_L(f)$, by the fixed-product argument of [Z1 §4](Centres.md). Its simple support is the two indicated positions. By (2), $z$ centralizes this diagonal, since an elementwise identical image modulo the odd core of a component must be the same component and the intersection with the odd core is trivial. In particular $D^f=D^z$. Thus the whole four preserves the pair, so some $f\ne1$ fixes $D$ individually, whether or not there was any movement. For this $f$, $C_D(f)$ contains either a noncentral involution or the quasisimple $J$ of (N). In the first case the involution and its $z$-conjugate commute and are distinct, so their product is a nontrivial involution in the odd core in (2). In the second case the projection of the commutators $[J,z]$ on $D/Z(D)$ generates the nonabelian simple image of $J$ since $J^z\le D^z$. This also contradicts (2).

Hence $z$ preserves every factor individually. If any $f$ interchanges two, $z$ again centralizes the fixed diagonal. It then acts trivially on each corresponding simple quotient and centralizes both factors by perfectness. If there is no interchange by $F$, apply (2) and (B) on any individual factor. In that application $O(C_L(f))\cap C_D(f)\le O(C_D(f))$. This proves Z5.

## 3. Repetition at an anchor

Suppose two selected components occur somewhere. Pass to a lift $z$ of their common central involution. The single transfers from §2 have distinct supports by LocalTransfer, so there are at least two selected components at the anchor $z$. There is a different conjugate $x$ of $z$ commuting with $z$, by [III, isolation](../../RankTwo/01-isolation.tex) and simplicity of $G$. Both ends of this pair have the same multiplicity at least two.

If $x$ stabilizes a selected factor $D$ at $z$ and fixes a noncentral involution there, choose an involution $u$ of $H_z$ lifting it and commuting with $x$. The fibre has odd size, so $x$ fixes an element in it. Take the $2$-part of this fixed element, which still projects to the given involution and has order two because the kernel is odd. The four $F=\langle z,u\rangle$ centralizes $x,z$. Each nonidentity member centralizes **another** selected component at $z$ on projection. Thus $\bar z_f$ is the selected central involution at each $f$, by §2. Apply Z5 to the product of all selected components at $x$. This forces $z$ to centralize an individual one, impossible for the distinct commuting anchors. In particular a conjugate anchor acting by inner automorphisms on the selected factors cannot occur, by (N).

Suppose $x$ interchanges $D,D^x$ at $z$. Choose an $x$-invariant Sylow $2$-subgroup in their product and a noncentral involution on its $D$-side. Lift the $2$-group generated by this Sylow subgroup and $\bar x_z$ to $H_z$ through the actual $x$. Let $a$ represent the chosen involution there. Then $a,a^x$ commute and differ by the distinct simple coordinates of their images. Thus
$$
                  y=x^a=x(aa^x)\ne x,\qquad [y,x]=1 .
$$
The image of $aa^x$ at $z$ lies in the perfect diagonal of the fixed product on $D,D^x$. This diagonal need **not** be isomorphic to $M$, but its simple quotient is $S$, of maximum order. Its centre is a $2$-group as it is a central image of $M$. In the common centralizer of $x,z$, take the terminal derived subgroup of the preimage of that diagonal. Its index there in the preimage is odd, so it contains $aa^x$. The layer entry of [P §2](../T08/01-ProjectedSelection.md) applies to this common perfect lift on the $x$ side. Thus $\overline{aa^x}_x\in E(X_x)$. Consequently $y$ preserves every selected factor at $x$ and acts by inner automorphisms on them. The preceding paragraph applied to the distinct commuting conjugate anchors $x,y$ excludes this case.

It follows that $x,z$ preserve all selected factors at each other and on each one the exceptional clause of (N) holds. Choose $D$ at $z$ and $D'$ at $x$. Let $J\le C_D(x)$ and $J'\le C_{D'}(z)$ be the prescribed quasisimple groups. The first is subnormal in $C_{X_z}(\bar x_z)$ by intersecting a subnormal chain for $D$ and then using (N). The second has the corresponding property at $x$. Both survive as components of the common quotient of $H_x\cap H_z$ by its odd core. Their centres there are respectively the images of $z$ and $x$, distinct by the common four. Hence the components commute.

We detail the consequence back at $z$, since the two odd kernels need not agree. Put $C=C_{X_z}(\bar x_z)$ and let $B$ be the perfect terminal derived preimage in $C$ of the image of $J'$ in $C/O(C)$. Each $b\in B$ sends the component $J$ of $C$ to a component with identical image modulo $O(C)$. Distinct components would commute and could not have the same nonabelian image. Thus $B$ normalizes $J$ and centralizes it, since $J\cap O(C)=1$. Moreover $B$ normalizes $D$, as $J$ is nonabelian and two distinct conjugate components of $X_z$ commute. Its action on $D/Z(D)$ centralizes the image of $J$ and is trivial by (N) and perfectness. Thus $B$ centralizes $D$. But $\bar x_z$ belongs to $B$, since its image is the central involution of $J'$ in the common quotient and the terminal derived preimage has odd index. This contradicts §2 and proves uniqueness of the selected component wherever it occurs.

## 4. The single occurrence

Suppose all selected component centralizers have projected rank at least two. The selected cover itself has rank at least two since it has both a central and a noncentral involution. Use [T08 C](../T08/04-Singleton.md) with all occurrences. Its large crossing conclusion applies because the centre involution is characteristic. Obtain $a,b$ with
$$
 F\le C_{R_a}(b),\qquad a\in F,\qquad |F|=4,\qquad
                         |R_a\cap R_b|\text{ odd}.
$$
Here $R_i$ is the preimage of the selected component centralizer. Choose a lift $z$ of the central involution at $a$ fixed by $\langle F,b\rangle$ in its odd fibre. This is an involution since the operator group is a $2$-group and we can take an invariant Sylow subgroup in the preimage of the central involution. Then $z\in R_a$. By §2 its image at every $f\in F^\#$ is the selected central involution. At $b$ the selected component is unique and normal. Equation (2), now used with $x=b$ without any assumption that $b$ is an anchor, and (B) give $z\in R_b$. This contradicts the odd intersection.

Thus some selected occurrence has projected centralizer rank one. Its component is normal by uniqueness, and the centre involution coincides with $\bar t_t$ since these are commuting involutions in that centralizer. This proves Z4. $\square$

## 5. Scope and arithmetic

The projection of $aa^x$ in §3 uses maximality of **simple** quotient order only. Repetition was tested on one fixed largest-order cover, and a smaller cover can survive on that particular diagonal. The use of T08 C occurs after uniqueness and hence does not assume that the selected component is normal at the outset. The fixed-point representations and products use the original table, subgroup and quotient masks, and odd Sylow lifting. The additional auxiliary subgroup $B$ in §3 is obtained by a derived chain of at most $|G|$ strict steps and all auxiliary automorphism tests are permutation searches bounded by the table sizes. See [Assembly](Assembly.md) for coding and the indexed witness convention.
