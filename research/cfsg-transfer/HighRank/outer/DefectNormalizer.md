# The normalizer of a maximal odd obstruction

## 1. Choice and statements

Let $G$ be finite. Use the maximum $m>1$ of simple quotient orders of components modulo the odd core in involution centralizers and a selection closed under larger central covers as in [Defect §1](../lifting/Defect.md). Use [LocalTransfer §§4–5](LocalTransfer.md) to extend the selection to all nontrivial $2$-subgroups. Write $H_P=C_G(P)$, $U_P=O(H_P)$ and $\mathcal A(P)$ for its active selected canonical lifts. These are the lifts $K$ for which $[K,O(K)]\ne1$. Write
$$
             D(P)=\prod_{K\in\mathcal A(P)} K,\qquad
             B(P)=\prod_{K\in\mathcal A(P)} [K,O(K)].
$$
Use a single subscript or argument $t$ for $\langle t\rangle$ at an involution. Choose $t$ maximizing $|B(t)|$ and assume this exceeds one. Set
$$
   B=B(t),\quad D=D(t),\quad H=C_G(B),\quad N=N_G(B),\quad
   R=O(H),\quad W=O(N),\quad X=N/W .
$$
Use a bar for images in $X$. Thus $B\le W$, $H\triangleleft N$, $R=H\cap W$, $B\cap H=Z(B)$, and $H$ contains $t$. For every nontrivial $2$-subgroup $P\le H$,
$$
             B(P)=B,\qquad N_G(P)\le N,\qquad
             \mathcal A(P)=\mathcal A(u)\quad
                     (u\in P\text{ an involution}).             \tag{1}
$$
Indeed the equalities are LocalTransfer (10), and the containment follows from the intrinsic definition of $B(P)$. This includes $H_P\le N$.

We prove the following conclusions without a catalogue hypothesis.

1. The families $\mathcal A(P)$ all come from a **single family of actual canonical lifts in $N$**, one over each selected component of $X$ outside $\bar H$. For any $P$ they are recovered by taking terminal derived groups of fixed subgroups in these lifts, with no loss of component order.
2. If $H$ has a four-group then the family in $N$ already equals every $\mathcal A(P)$. In particular $N=N_G(D)$, $[D,H]\le Z(B)$ and $H/C_G(D)$ is odd abelian. The two normalizers in the tightness theorem of Defect now agree.
3. In all ranks $[D,H]\le R$. The possible variation of the lifts in rank one is described below.

When $G$ is nonabelian simple, $N$ is proper since $1\ne B$ is odd and $G$ contains $t$. Every simple factor used in $X$ is then in a proper section of $G$.

## 2. The common family in the normalizer

Call a component $L$ of $X$ selected if it is isomorphic to a selected component at an involution. Take
$$
   \mathcal L=\{L:L\text{ a selected component of }X,\ 
                               L\not\le\bar H\},\qquad
   \widetilde{\mathcal A}=\{\widetilde K_L:L\in\mathcal L\},
$$
where $\widetilde K_L$ is the canonical lift of $L$ in $N$. These are $N$-invariant lists. We claim a bijection, for each $1\ne P\le H$ of $2$-power order,
$$
 \begin{split}
       \mathcal L&\longrightarrow\mathcal A(P),\\
       L&\longmapsto K_L(P)=C_{\widetilde K_L}(P)^{(\infty)},\\
       \overline{K_L(P)}&=L,\qquad O(K_L(P))=K_L(P)\cap W .
 \end{split}                                                   \tag{2}
$$

Projection $H_P=C_N(P)\to C_X(P)$ is onto by fixed lifting through $W$ and has odd kernel. Let $K\in\mathcal A(P)$. Its image $\bar K$ is a canonical lift in $C_X(P)$, by [LocalTransfer §1](LocalTransfer.md). It cannot lie in $\bar H$. Indeed $HW$ acts on $B$ by a solvable group whereas $K$ induces a nontrivial perfect group there by $[K,[K,O(K)]]=[K,O(K)]$. By (2) of LocalTransfer in $X$ at $\bar H$ we have
$$
                      \bar K\le E(X),\qquad [\bar K,\bar H]=1.
$$
More precisely, the coordinate rule (3) there gives just one orbit of supporting components. Some such component $L$ is outside $\bar H$, for otherwise the entire orbit product would lie inside. By the component dichotomy $[L,\bar H]=1$, so $P$ fixes $L$ pointwise and that orbit is a singleton. Its fixed simple coordinate is the entire simple group. Formula (5) of LocalTransfer gives $\bar K=L$ including its center. Since $O(L)=1$, the odd kernel from $K$ is $O(K)$. Thus $L$ occurs with its isomorphism type already at an involution by (1), and lies in $\mathcal L$.

Conversely each $L\in\mathcal L$ is fixed pointwise by $P$, so it supplies a component modulo the odd core in $C_X(P)$ with actual lift $L$. Indeed $L$ is subnormal there, and $O(C_X(P))$ meets $L$ trivially since $L$ has $2$-group center. Its corresponding lift in $H_P$ is the terminal derived group of the preimage of $L$ under the projection to $C_X(P)$. This follows by odd solvability even if $O(C_X(P))$ is larger than one. The lift projects onto $L$ by perfectness and its odd core is its kernel. It lies in $\widetilde K_L$ because the full preimage in $N$ has solvable quotient by its terminal derived group. Since $C_{\widetilde K_L}(P)$ is contained in the preimage in $H_P$, this proves the formula for $K_L(P)$ in (2).

This lift must be active. Otherwise by LocalTransfer (8) it would centralize $U_P$, hence $B\le U_P$, putting it in $H$. This would give $L\le\bar H$. The two constructions are inverse by uniqueness of the terminal derived lift. In particular
$$
   \widetilde K_L=K_L(P)\,O(\widetilde K_L),\qquad
   [\widetilde K_L,H]\le R.                                    \tag{3}
$$
The last containment uses normality of $H$, $[L,\bar H]=1$ and $H\cap W=R$.

Put $\widetilde D=\prod_{L\in\mathcal L}\widetilde K_L$. This is normal in $N$ and
$$
       D(P)\le\widetilde D,\qquad
       [\widetilde D,H]\le R,\qquad
       B\le[\widetilde D,W]\le W.                              \tag{4}
$$
Thus the normalizer recovers a common family even when there is just one involution in a Sylow $2$-subgroup of $H$. The order test for the components on the right of (2) is exact, independent of the sizes of the other components in $X$.

## 3. A four-group eliminates variation

First, every Sylow $2$-subgroup $S$ of $H$ containing $t$ centralizes $D$, by (1) applied to $S$. In fact $\mathcal A(S)=\mathcal A(t)$ and each of its members lies in $C_G(S)$. Suppose $S$ contains a four-group $F$. For each $a\in F^\#$ the active family at $a$ is exactly the family at $t$, so $H_a$ normalizes $D$. By coprime centralizer generation,
$$
               R=\langle C_R(a):a\in F^\#\rangle
                      \ \le N_G(D).
$$
Now $D^h\le DR$ for every $h\in H$ by (4). Since $D$ is normal in $DR$ and $DR/D$ is solvable, the perfect group $D^h$ equals $D$. Thus $H$ normalizes $D$.

Every involution $u$ of $H$ is conjugate within $H$ to one in $S$. Hence $D(u)=D$, so $N\le N_G(D)$ by transport from $t$. Conversely $N_G(D)\le N$ by $B=[D,O(D)]$. The family is intrinsic to $D$ in this situation. In fact the components of $D/O(D)$ are precisely the images of the members of $\mathcal A(t)$. This follows from $O(D)=D\cap U_t$ and the product of the indicated components in $X_t$. Each member is a perfect subgroup surjecting onto one component and thus is the terminal derived group of its preimage. Consequently $N$ permutes this family.

For each $K\in\mathcal A(t)$ we have $K\triangleleft D\triangleleft N$. Hence $K$ is the canonical lift in $N$ of its image in $X$, by (2) and perfectness. Applying this to all members and using (2) again proves
$$
       \mathcal A(P)=\widetilde{\mathcal A}=\mathcal A(t),
       \qquad D(P)=\widetilde D=D,\qquad [D,W]=B                \tag{5}
$$
for every $1\ne P\le H$ of $2$-power order. The last equality is (8) of LocalTransfer in $N$ applied to these canonical lifts, or follows directly from the displacement calculation there.

Finally any $h\in H$ centralizes $B$ and normalizes $D$. On each $K$ in this family the same nontrivial perfect action on $B$ distinguishes $K$ from every other member, by their odd commutators. Hence $K^h=K$. The projection of $h$ on $K/O(K)$ is trivial by central displacement through the perfect action on $B$ modulo its odd core. It follows that $[K,h]\le [K,O(K)]$ by a second central displacement. Thus
$$
                 [D,H]\le B\cap H=Z(B).
$$
Since $H$ centralizes $Z(B)$, the map $h\mapsto(d^{-1}d^h)_{d\in D}$ is a homomorphism from $H$ to a direct power of $Z(B)$ with kernel $C_G(D)$, which lies in $H$ since $B\le D$. This proves the odd abelian quotient assertion. No step claims that an arbitrary odd element centralizing $B$ must centralize $D$.

## 4. Rank one and a normal nilpotent subgroup

Assume $H$ has $2$-rank one. By the rank-one result of Part II, Chapter 1, $H/R$ has a unique involution, and every involution of $H$ is $R$-conjugate to $t$. To see the last point directly, the products of any two involutions of $H$ belong to $R$ by that result, and a square root in their cyclic group conjugates one involution to the other. Since $H\triangleleft N$, this gives
$$
                    N=R H_t,\qquad W=R C_W(t).                 \tag{6}
$$
In particular the projection $H_t\to X$ is onto and identifies $X_t$ with $X$, since the kernel is odd and $O(X)=1$. Also $C_W(t)=U_t$. The image $\bar t$ is central in $X$.

Put
$$
                 J=[R,D],\qquad J_K=[R,K]\quad(K\in\mathcal A(t)).
$$
These are actual subgroups of $R$. We claim
$$
 \begin{gathered}
   J\triangleleft N,\qquad J\le F(R),\qquad J=[J,D],\\
   \widetilde K_L=K J_K\quad(K=K_L(t)),\qquad
   \widetilde D=D J,\qquad [\widetilde D,W]=B J .              \tag{7}
 \end{gathered}
$$
Here $F(R)$ is the Fitting subgroup. Indeed $J$ is normal in $R$ by displacement and is normalized by $H_t$ since $H_t$ normalizes $R,D$. Perfection and odd solvability give $J=[J,D]$ as in [OddAction §1](OddAction.md). The same applies to $J_K=[J_K,K]$.

For $h\in C_R(t)$ the action test [Defect §2](../lifting/Defect.md) at $t$ gives $[D,h]\le B$, since $h$ centralizes $B$. Hence
$$
                         [D,C_R(t)]\le Z(B).
$$
Now $Z(B)\le R$ is central in $R$ because $R\le H$. Apply [OddAction](OddAction.md) modulo $Z(B)$ with $Y=R/Z(B)$ and actor $D$ centralizing $t$. Its hypothesis holds by even-action fixed lifting through $Z(B)$. Thus $J$ is nilpotent, and normality gives $J\le F(R)$.

The group $K J_K$ is perfect by the displacement identities and lies in the full preimage $K W$ of $L$. It is normalized by $R$ since $R$ normalizes $J_K$ and $K^R\le K J_K$. Also $C_W(t)=U_t$ normalizes $K,R$, hence $J_K$. By (6) this proves normality in $K W$. The quotient is solvable, so $K J_K$ is precisely the terminal derived group. Multiplying over the list proves $\widetilde D=D J$, since the $J_K$ are normal in $R$ and their product is $[R,D]$ (each is permuted by $D$, which normalizes each $K$). Now $[D,C_W(t)]=B$, $[D,R]=J$ and $J\triangleleft N$ give the last equality in (7).

This description also gives an exact test for the absence of variation:
$$
 \begin{split}
  \widetilde{\mathcal A}=\mathcal A(t)
     &\quad\Longleftrightarrow\quad N=N_G(D)\\
     &\quad\Longleftrightarrow\quad J\le Z(B)\\
     &\quad\Longleftrightarrow\quad [\widetilde D,W]=B .       \tag{8}
 \end{split}
$$
Indeed equality of families makes $D$ normal in $N$ and the reverse normalizer inclusion always follows from $B=[D,O(D)]$. If $D$ is normal in $N$, the action argument at the end of §3 gives $[D,H]\le Z(B)$ with no rank restriction. The last equivalence follows from (7) and $J\le H$. Finally if $J\le Z(B)$ then $K J_K$ is perfect with $K$ normal in it, as $J_K\le B\le U_t$ normalizes $K$. Its odd quotient by $K$ is trivial, proving the first equality.

## 5. A visible quotient when the lifts vary

Suppose the equivalent tests (8) fail. Put $Z=J\cap Z(B)$ and let
$$
                  A=J/(J'Z).
$$
This is a nontrivial abelian odd group since $J/Z\ne1$ is nilpotent. It is an $N$-section, $[A,D]=A$, and $t$ inverts it. For the latter claim the plus summand lifts to $C_J(t)$ by parity on odd fibers. Its image is centralized by $D$ since $[D,C_J(t)]\le Z$. Projecting $[A,D]$ onto this summand proves that it vanishes.

As $N=R H_t$ and $t$ commutes with $D$ it is useful to know which larger actions remain on such a section. On $A$, $D$ gives a nontrivial perfect group and the entire Sylow $2$-subgroup of $H$ through $t$ acts commuting with $D$. Its unique involution acts by $-1$, so every nonidentity element of this Sylow subgroup acts fixed-point-freely there. For some odd prime $\ell$ the quotient $A/\ell A$ is nonzero. On that elementary quotient $D$ still acts with full commutator and $t$ still acts by $-1$. In particular the characteristic of this surviving module can be chosen to divide $|F(R)|$. The argument does not assume the representation is semisimple.

If $S$ is a Sylow $2$-subgroup of $H$ through $t$, then $C_S(D)=S$ by (1). Also $C_G(D)\le H$ has the same Sylow order. The odd abelian assertion of §3 holds on $N_H(D)/C_G(D)$ even in this varying case, by the identical displacement argument. Everything outside $N_H(D)$ responsible for conjugating the family can be represented in $R$ by (6). Formula (7) bounds the enlarged common family by a nilpotent extension of the original one. It does not imply that $R$ is nilpotent.

## 6. Checks and limitations

All the normality tests and all lifts above use only the input table. A strict normal or derived chain has length bounded by the table order. Sylow and family lists use subgroup masks, and commutator subgroups are obtained by bounded closure. The auxiliary bound for the linear step of OddAction is stated there. The arguments apply without assuming that different selected lifts commute before taking the quotient, or that any involution of $H$ is central in a Sylow subgroup of $G$.

In rank one the possibility in §5 is genuine for general finite groups. For instance take $D_0=A_5$ and its augmentation module $V$ of degree four over $\mathbf F_7$, with $[V,D_0]=V$ by double transitivity or direct subtraction of basis vectors. Let $Y=(V_1\oplus V_2)\rtimes(D_0\times\langle t\rangle)$ with two copies of this module, $D_0$ acting identically on both, and $t$ acting by $+1,-1$ respectively. Then $C_Y(t)=(V_1\rtimes D_0)\times\langle t\rangle$. Its unique canonical lift is $V_1 D_0$, with $B=V_1$. Involutions projecting nontrivially to $D_0$ have solvable centralizer since involution centralizers in $A_5$ are fours, and all others are conjugate to $t$. Thus this is a maximum. Here $H=(V_1\oplus V_2)\rtimes\langle t\rangle$, $N=Y$, $J=V_1\oplus V_2$, and the common lift in $N$ is $(V_1\oplus V_2)D_0$. This example concerns the general normalizer assertion. Its ambient group is not simple.
