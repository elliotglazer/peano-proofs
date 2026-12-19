# Only a central involution of the simple quotient is needed in a crossing

## 1. Result and hypotheses

Use **all** the assumptions of [Cross §1](../lifting/Cross.md#1-setting-and-conclusions) and its constructions through §§2–5. In particular the original distinct indices satisfy
$$
       C_j\cap N_i\ \text{contains no four-group}\quad(i\ne j).
                                                               \tag{1}
$$
Use $a$ chosen there, $H=H_a$, $X=H/O_a$, $U=C_j^*$ where the star denotes image in $X$. Keep the letters $t,u,x,r,y$ for the images of the indicated elements of Cross. Thus $t\in C_i^*$, $u\in U$ are commuting involutions, $r\in C_i^*$ sends $u$ to $ut$, and $x\in U$ sends $t$ to $tu$. The odd element $y\ne1$ centralizes $U$ and $y^t=y^{-1}$.

**Theorem AC.** There is exactly one active component $L$ of $X$. One has
$$
              u,t,y\in L,\qquad u\in Z(P)
$$
for a Sylow 2-subgroup $P$ of $X$ containing both $u,t$. Moreover $r,x$ normalize $L$. Write $S=L/Z(L)$ and use bars for images in $S$. Then
$$
  1\ne\bar u\in Z(\overline{P\cap L}),\qquad
  \overline{P\cap L}\in\operatorname{Syl}_2(S),\qquad
  1\ne\bar y\in O(C_S(\bar u)),\qquad
  \bar y^{\bar t}=\bar y^{-1}.                                 \tag{2}
$$

In particular it suffices to exclude a nontrivial odd core at **inner 2-central involutions** of a candidate simple quotient. The involution is called 2-central when it belongs to the centre of a Sylow 2-subgroup. This test needs no description of the automorphisms of that quotient. It is a necessary condition for this crossing, with more hypotheses than the calculation of $\Delta_X(V)$ for arbitrary fours.

## 2. Projected attachments

Both $C_i,C_j$ lie in $H$ since they centralize $D$, and $O_a\le N_i\cap N_j$ by [Cross §4](../lifting/Cross.md#4-locating-a-nontrivial-odd-element). For each $k$ in their two $H$-orbits of indices put
$$
            U_k=C_k O_a/O_a,\qquad M_k=(N_k\cap H)/O_a .
$$
These are defined since $O_a$ is normal in $H$. Conjugation on indices factors through $X$, $M_k$ is the point stabilizer, and $U_k\triangleleft M_k$. Each $U_k$ contains a four since $C_k$ does and the kernel is odd. We use
$$
 \begin{array}{ll}
     C_X(d)\le M_k & (d\in U_k,\ |d|=2),\\
     U_k\cap M_l\text{ contains no four} & (k\ne l).
 \end{array}                                                     \tag{3}
$$

Indeed an involution in $U_k$ lifts to an involution $d_0\in C_k$. For $g$ fixing its image, the involutions $d_0,d_0^g$ lie in $\langle d_0\rangle O_a$, so are conjugate there by an element of $O_a$ by Sylow conjugacy. This adjusts $g$ into $C_H(d_0)\le N_k$ by the original tightness, proving the first claim. For the second, the preimage of a four in $U_k\cap M_l$ under $C_k\to U_k$ lies in $N_l$ because $O_a\le N_l$. Its Sylow 2-subgroup is a four, contradicting (1). These arguments also show $U_k\cap U_l$ odd for distinct indices, by lifting a common involution and adjusting through $O_a$, which normalizes both groups upstairs.

Take $P$ Sylow at two in $M_j$ containing $\langle t,u\rangle$, possible since $t\in C_X(u)$. Then $T=P\cap U$ is Sylow in $U$ and contains a four. If $g\in N_X(P)$, that four lies in $U\cap M_{j^g}$, hence $g\in M_j$ by (3). Normalizer growth in a 2-group now proves $P$ Sylow in $X$.

The subgroup $C_U(t)$ contains $u$ and has rank one by (3) at $i$. It has no other involution commuting with $u$. The normal 2-subgroup $T\ne1$ of $P$ meets $Z(P)$ in an involution. Such an involution commutes with both $t$ and $u$, so it is $u$. Thus
$$
                        u\in Z(P).
$$
This reasoning only uses uniqueness among involutions commuting with $u$. A general group of 2-rank one need not have a unique involution. Choose any four $V\le T$ through $u$ by adjoining another involution of $T$.

## 3. Isolating a putative outer action

Let $L$ be active. Write $P_L=P\cap L$, Sylow in $L$ since $L$ is subnormal. This last assertion follows along a subnormal chain by the normal-subgroup formula $|P\cap N|=|N|_2$ at each step. We do not require $P$ to normalize $L$.

Suppose $U\cap L$ has odd order. Then $V$ centralizes $P_L$. For $v\in V^\#$, the commutator with $P_L$ belongs to $L$ since $v$ normalizes $L$ by [Cross §5](../lifting/Cross.md#5-passing-to-an-active-simple-section). It also belongs to $P\cap U$ by $T\triangleleft P$, proving the assertion.

Consider $W=L\langle u\rangle$. The involution $u$ is outside $L$ on this supposition, and $P_L\langle u\rangle$ is a Sylow subgroup of $W$ containing $u$ centrally. Any $W$-conjugate of $u$ in this Sylow group is $u^g$ for some $g\in L$, and centralizes $V$. By (3),
$$
                    V\le U\cap C_X(u^g)\le U\cap M_{j^g},
$$
so $g\in M_j$. Hence $u^g\in U$. Its product with $u$ lies in $L\cap U\cap P=1$, yielding $u^g=u$.

It follows that $u$ is isolated in $W$. Any conjugate commuting with $u$ can be brought into $P_L\langle u\rangle$ by $C_W(u)$ since that group contains this entire Sylow subgroup. By [Part III, the isolated-involution theorem](../../RankTwo/01-isolation.tex#L795), $u$ is central modulo $O(W)$. But $O(W)$ maps trivially to $W/L$ and is a normal odd subgroup of $L$. It is trivial since $L$ is quasisimple with 2-group centre. Thus $u$ centralizes $L$, contrary to activity and Cross §5. We have proved
$$
                     |U\cap L|\ \text{is even}.                 \tag{4}
$$

An involution in this intersection centralizes every other component of $X$. Every involution of $U$ acts nontrivially on each active one by Cross §5. This proves uniqueness, since an active component exists there.

## 4. Locating the two axes and the odd element

Now $t$ normalizes $L$ since it inverts $y$ and this component is the only active one. Also $U$ normalizes $L$ since $U$ centralizes $y$. Thus $T\cap L$ is Sylow at two in $U\cap L$ and is nontrivial by (4). It is normalized by $t$ since $t\in P$. The involutions in it form an odd-sized set by pairing non-self-inverse elements. Hence $t$ fixes one. Such an involution commutes also with $u\in Z(P)$ and must equal $u$ by §2. In particular $u\in L$.

If $r$ moves $L$, then $u^r=ut$ belongs to a different commuting component. Thus $t$ acts on $L$ just as $u$ does. Since $u$ centralizes $y$, the induced action of $t$ commutes with the action of $y$ on $L$. But $t$ inverts $y$ of odd order and the latter acts nontrivially on $L$. This contradiction gives $L^r=L$, so $t=u u^r\in L$. Finally $y$ normalizes $L$. Since $t\in L$, its commutator with $y$ lies in $L$ and is a square of $y$ or its inverse. Odd order gives $y\in L$.

The image $\bar u$ is nonidentity by the nontrivial action of $u$ in Cross §5. It is 2-central because $u$ centralizes $P_L$ and its image is Sylow. By [Cross (4)](../lifting/Cross.md#1-setting-and-conclusions), the image of the action of $y$ on $S$ lies in the odd core of the centralizer of the action of $u$ in $\langle S,V^*,y^*\rangle$. Both actions are inner and correspond exactly to $\bar y,\bar u$. Intersect the normal odd subgroup with $C_S(\bar u)$ to obtain (2), since $\bar y$ is nontrivial by activity. This last step is important when $Z(L)$ has even order. It does not assume surjectivity of $C_L(u)\to C_S(\bar u)$.

## 5. Scope

Only the displayed inherited no-four restriction, the active-component conclusions and the isolated-involution theorem are used in these deductions. No presentation recognition or additional finite computation is required. The constructions are subgroup tests on $H$ and its quotient. A Sylow subgroup is found by searching subgroup masks for the full 2-part and a conjugacy by testing group elements. The argument is compatible with the bounds of [Cross §6](../lifting/Cross.md#6-normalized-odd-subgroups-and-the-transposition-constraint) and [Part III](../../RankTwo/01-isolation.tex).
