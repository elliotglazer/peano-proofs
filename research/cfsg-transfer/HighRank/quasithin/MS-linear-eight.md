# Finishing the long linear distance calculation

Assume PUHyp, PUMin, IsSL3Full and $d>4$. Take $n=d/2$ and the notation of [MS-linear-mirrors](MS-linear-mirrors.md), with $n\ge4$, displacement planes at all incidences, and the simple top assertion (252). At a vertex $a$ put $B_a=\{w\in W_a:[w,L_a]\le X_a\}$. A neighbor $u$ of $a$ in steps is active at $a$ if $X_u\not\le B_a$.

We prove the remaining assertions of S44, including the exact critical distance and both incidence indices. We do not assume that an arbitrary active step extends to a straight critical path in advance.

## 1. The plane at the third vertex from the far end

Let $0,1,\ldots,n$ be any straight critical path. Put $R=[X_0,X_n]$ and $C=C_{U_0}(X_n)$. We claim
$$
           C=P_{n-2}^-\le D_{n-3},\qquad
                           |\pi_{n-2}T_{n-2}^-|\ge q^2 .           \tag{253}
$$

Choose a nonzero vector $r\in R$. If $B$ is a plane of $U_0$ not containing $r$, then $X_n$ moves $B$. Indeed if it preserved $B$, it would centralize $U_0/B$ since its order is a power of two. This would put $R$ in $B$. Now (246) gives a straight shifted critical path $-1,0,\ldots,n-1$ with $P_0^-=B$. Apply (246) again, to the new path, choosing any plane at $-1$ moved by $X_{n-1}$. We obtain $-2,-1,0,\ldots,n-2$ straight and critical. Thus
$$
          R_B=[X_{-2},X_{n-2}]\le P_{-2}^+\cap P_{n-2}^-
                                    \cap D_{-1}\cap D_{n-3}.
$$
The last two containments follow from (235). The mirror at $-1$ puts $R_B$ in $B$. Also $X_{n-2}\le Q_n$ as $n\ge4$, so $R_B$ centralizes $X_n$. Therefore $R_B\le B\cap C$.

The fixed space $C$ is proper and contains $R$. Since $r\notin B$ yet $R_B$ has order at least $q$, $C$ is a plane and $R_B=B\cap C$ is a line of it. Varying $B$ gives every line of $C$ other than $Fr$. In particular two of these subgroups meet trivially, even for $q=2$. They span $C$ and lie in $P_{n-2}^-\cap D_{n-3}$. Both planes have order $q^2$, proving the first part of (253). For the second part take the corresponding two images of $X_{-2}$ at $n-2$. They lie in $\pi_{n-2}T_{n-2}^-$ and have order at least $q$ by criticality. Their displacement lines are disjoint, so the images intersect trivially. The size of their product gives the index bound.

In particular for every straight critical path,
$$
                     P_n^-\le D_{n-1},\qquad P_0^+\le D_1 .        \tag{254}
$$
For the first inclusion use the inverse mirrors at $n-2,n-1$ to transport $P_{n-2}^-\le D_{n-3}$ first to $P_{n-2}^+\le D_{n-1}$ and then to $P_n^-\le D_{n-1}$. Use the reversed path for the second. The mirrors need only transport one adjacent pair at a time.

## 2. Every active step

Let $u$ be active at $a$ and $H=\langle X_u^{M_a}\rangle$. Then
$$
                          [W_a,L_a]\le H .                          \tag{255}
$$
In fact $X_a\le H$ by the common subgroup $\Omega_1 Z(T_{au})$. The image of $H$ in $W_a/N_a$ has nontrivial action, since otherwise $[H,L_a]\le N_a$, hence $[H,L_a,L_a]\le X_a$ by (219a). This would give $[H,L_a]\le X_a$ by perfection, contradicting activity. Thus the image contains the full simple summand in (252). Consequently $W_a/HN_a$ is fixed by $L_a$. Also $HN_a/H$ is fixed since $[N_a,L_a]\le X_a$. Perfection gives (255).

Fix a critical pair $a,b$ and let $c$ be the neighbor of $b$ towards $a$. For the incidence $\rho$ at $a$ towards $b$ we have $J_\rho\le Q_c$ by distance. By (197) and (255)
$$
                     W_a=J_\rho[W_a,L_a]\not\le Q_c,
                          \qquad H\not\le Q_c.
$$
So some $g\in M_a$ gives $gu,c$ critical through $a$. This puts the prescribed ordered step $(u,a)$ at the start of a critical path up to transport.

Next, at any ordered critical path $v_0,v_1,\ldots,v_n$, its first neighbor $v_1$ is active at $v_0$ by (233). The same argument takes some conjugate of $v_1$ about $v_0$ as a new first vertex, dropping $v_n$ and preserving criticality. The new path is straight at $v_0$. Also its new ordered first step is a transport of the **reverse** of the old one. After an even number of these extensions at least $n-1$ and at most $n$, the path is straight throughout and its ordered first step is a transport of $(u,a)$. Applying (254) and transporting back gives
$$
                      u\text{ active at }a
                          \quad\Longrightarrow\quad
                           P_u^{ua}\le D_a .                       \tag{256}
$$
This is EndNabla, with activity defined for the whole neighbor subgroup. Existence of a critical pair at every starting vertex here follows by transitivity from (232).

## 3. Incidence and central action

At a fixed incidence $\rho$ at $a$, write $K=\Omega_1 Z(T_\rho)$. For every $u$ through $\rho$, active or otherwise, $P_u^\rho\le B_a$. For active $u$ use (256) and $P_u^\rho\le X_u\le W_a$. For inactive $u$ and for $u=a$ the result is immediate. The cocycle test [MS-linear-edge §1, (141)](MS-linear-edge.md) therefore gives
$$
                         P_a^\rho\le K .                           \tag{257}
$$
Only its first section is used. Its argument takes the characteristic subgroup $[J_\rho,T_\rho]\le B_a$ and uses PUMin and the transvection cocycle. It makes no distance-four assumption.

Since $K=C_{X_a}(T_\rho)$, $X_a=U_a\times Z_a$ and $Z_a\le Z(M_a)$, (257) gives $K=P_a^\rho\times Z_a$. Indeed $C_{U_a}(T_\rho)$ contains the plane and is proper by nonzero displacement. The image of $T_\rho$ lies in the group of additions from $U_a/P_a^\rho$ to $P_a^\rho$, of order $q^2$. By (253) and incidence transitivity equality holds and
$$
                |X_a:K|=q,\qquad |T_\rho:Q_a|=q^2.                \tag{258}
$$

We also have
$$
                          [W_a,Q_a]\le Z(M_a).                      \tag{259}
$$
For each neighboring generator $X_u$ the displacements by $Q_a$ lie in $P_u^{ua}\le\Omega_1 Z(T_{ua})$, so centralize $Q_a$. For active $u$ they centralize $L_a$ by (256). For inactive $u$ fix $h\in X_u$. Consider
$$
                   Q_a\longrightarrow U_a,\quad
                         y\longmapsto p_a([h,y])
$$
using (219a). This is a homomorphism since $Q_a$ acts trivially on the projected group. Its image is $L_a$-invariant since conjugation by $L_a$ changes $h$ by members of $X_a$, centralizing $Q_a$. The image has order at most $q^2$ by the bound on $P_u^{ua}$, so is zero by irreducibility. Thus $[X_u,Q_a]\le D_a$ also in this case. Generation and $M_a=L_aQ_a$ prove (259).

## 4. The exact distance

Take the extended path of [MS-linear-mirrors §3](MS-linear-mirrors.md). On the reversed straight critical path $n+2,n+1,\ldots,2$, (253) and (257) give
$$
                    P_{n+2}^-=C_{U_{n+2}}(X_2)=P_4^+ .
$$
Here $X_2\le T_{n+2}^-$ is nontrivial in projection. By (254), $P_{n+2}^-\le D_{n+1}$, so (243) gives $P_n^+=P_{n+2}^-$. If $n>4$, the group $X_0$ centralizes $X_4$, so centralizes $P_n^+=P_4^+$. This contradicts (248) at $i=0$. In conjunction with (244) we have proved
$$
                            n=4,\qquad d=8 .                        \tag{260}
$$

## 5. Source comparison and checks

This completes [S44 in S4Stmt](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Quasithin/MS93/S4Stmt.lean) under its long linear hypotheses. The ordered-step conclusion is (224), straight existence (232), the rotation statement (246), IsC1 (252), and the last three requirements (258), (259), (260). In the holomorph amalgam the one-ball kernel at an incidence is $T_\rho$ itself and at $a$ is $Q_a$, the core in $M_a$ of the incident 2-group. Thus the source $ZH$ is precisely $K$ and both relative indices have the indicated orientation.

Compared source files in the pinned MS93 directory follow.

| File | Git blob |
| --- | --- |
| Amalgam | 4dbc07482839c4fd41eeba9143f5c8c7a45d80c3 |
| S4Stmt | d66a80ca1050a052e5ce060754ba069729f45a95 |
| S4A44Inputs | fc7d6eb9bc345e9623e1f01f5e71c5337c3bdbbe |
| S4A44Nabla | 92c7c9890764a4a9fb6571d595bf88df3eb9246e |
| S4A44End | 395a41a2594ee5e96b314400a4584f90e88329a6 |
| S4A44E1 | da062f87b3f76053d4e9eba0597c241e41bc1e42 |

* In §1 the second rotation is allowed by straightness of the first shifted critical path. This avoids a second orbit-module calculation for the rotated incidence. The lower bound uses two disjoint groups with product of size at least $q^2$, with no commutation assumption in that bound.
* Neither (253) nor (256) uses (257). To justify (256) both the ordered type of the first step and its reverse were tracked. Skipping this parity check could establish the opposite inclusion.
* In (259) projecting onto $U_a$ is legitimate on $[W_a,Q_a]$ by (219a), even before knowing (259). There is no assumption that a vector fixed modulo $X_a$ admits a fixed representative.
* All arguments take place in transported finite groups along paths. The longest search in §2 involves an initial choice followed by at most $n$ shifts. The two rotations, tests of activity, mirror elements and the two element orders in (253) can each be found by bounded search. The only module inputs are those in (252) and the earlier cocycle test.
* These statements concern the distance and local action. Identifying the full structure of $[Q,L]$ in the distance-eight case is the next assertion, separate from S44.

Local SHA-256 inputs follow.

```
MS-linear-mirrors.md 23F8E5B4DFF5676C257E71CDB29C0851861385834C5C72BE59E3546D46DB4210
MS-linear-straight.md B265EFF1A0348E38641E73E29F2F1A3C71586F67CDBB4D34AC38A108D886158B
MS-linear-orientation.md D1E5C7A05CC6E3F0FDF16509C199AB406A20CA72334FB3E26E554A6A6060C8BB
MS-linear-edge.md 054F43180E6156B27854FB83A5D7668FE5EE9B8A8100FA0B17BD89F43E084648
MS-linear-top.md 237882554BEDAFAE3D081D89D3E399494394050BDF3ECDCC7BBB24B508462509
MS-linear-path.md 2E916E352F23ED27F88E384DCCAD3A4D5A706C64048B617CFB2C1145CE230AC5
MS-linear-shift.md 7585B57F2D94DDB453AD1336ECAE3328B73AE8030CCD6DE9547A92D1F334BC5C
```
