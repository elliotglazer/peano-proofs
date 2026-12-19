# B5 · Completion of the paired case

**Theorem.** Under the selection and transfer hypotheses of [Components](Components.md), the universal rank-at-least-two component $J$ obtained there has **no commuting conjugate** distinct from itself. In particular it is standard.

This is a conditional finite-group argument. It uses the catalogue witnesses of simple sections of proper subgroups required by $K_C(G)$, the local lifting and outer order inputs specified in Components, the odd-order input there, and the rank and isolated-involution inputs referenced in the preceding notes. It does not classify an ambient standard-component group.

Blocks of size at least three have already been excluded by [SharedCentres](SharedCentres.md) and [Noncentral](Noncentral.md). For blocks of size two with odd centre use [Crossings](Crossings.md). It remains to finish the paired case with even centre. Use the notation of [EvenPairs](EvenPairs.md) and [Interchanges](Interchanges.md). In particular an individual crossing between $i=\{A,B\}$ and $j=\{K,L\}$ means that a factor involution of one block preserves both factors of the other individually. The groups $U_A=A\cap N_j^\circ$, $M_A=A\cap N_j$ have Sylow subgroups $P_A\le H_A$ inside a Sylow subgroup $S_A$ of $A$, and similarly for the other factors. A factor involution is *central* or *noncentral* according to its own factor.

## 1. Noncentral factor involutions fix only their attached block

First consider an individual crossing and two opposite factors $A,K$ with $|P_A|=|P_K|$. Interchanges §2 proves that both interchange, meaning $[H_A:P_A]=[H_K:P_K]=2$. By §4 there $H_A<S_A$ and $H_K<S_K$. The calculation of §§5–6 and [Directions](Directions.md) proves that all involutions of $P_A,P_K$ are central in their respective factors. This holds for all involutions in $U_A,U_K$ by Sylow conjugacy inside those subgroups.

Here is how to use the equal-order conclusion in an arbitrary individual crossing. If $H_A<S_A$ choose $t\in N_{S_A}(H_A)-H_A$ as in Interchanges §1, so $t^2\in H_A$ and $[t,E_K]\le E_A$ for $E_K=P_K[2]$, $E_A=P_A[2]$. Then
$$
       j^t\ne j,\qquad j^{t^2}=j,\qquad
       E_K^t\le K^t\cap N_j^\circ .
$$
Indeed $t\notin M_A$ by the Sylow intersection and $k^t$ differs from $k\in E_K$ by a member of $E_A$ preserving $K,L$. Thus $j^t,j$ have an individual crossing. The two opposite intersections for $K,K^t$ have equal Sylow orders: conjugation by $t$ takes $K\cap N_{j^t}^\circ$ onto $K^t\cap N_j^\circ$. The equal-order conclusion forces $E_K^t$ to be central in $K^t$. Hence $E_K$ is central in $K$.

In every individual crossing at least one of $H_A,H_K$ is proper in its Sylow group. Otherwise both $P_A,P_K$ would have index two in full Sylow groups by Interchanges §1, and the equal-order conclusion above rules that out. If just one of $H_A,H_K$ were full, the preceding paragraph applied from the proper side would make every involution of the full Sylow group central, since all involutions of each $H$ lie in its $P$. This contradicts Noncentral and Sylow conjugacy. Thus both are proper and the preceding paragraph applies in both directions.

We have proved that **any factor involution preserving the opposite two factors individually is central in its factor**. By [Paired §1](Paired.md) a noncentral factor involution cannot interchange those factors either. Consequently a noncentral factor involution fixes exactly its own block.

## 2. Central factor involutions cannot interchange either

Suppose a central involution $w\in K$ interchanges $A,B$. The diagonal argument of EvenPairs §2 supplies a noncentral involution $x\in A$ and a noncentral involution $v\in K$ such that $w^x$ centralizes $v$. In detail, the diagonal $a\mapsto aa^w$ acts as the full inner group on $K$, inducing an isomorphism $A/Z(A)\to K/Z(K)$. Choose an involution of the first quotient lifting to an involution in every central extension, as justified in EvenPairs §1. Take $x$ lifting it and $v$ lifting its image. Then $xx^w$ acts on $K$ as $v$, and $w^x=w(xx^w)$ centralizes $v$.

By attachment of $w^x$, the involution $v$ fixes $j^x$. By §1 it fixes only $j$. Thus $x$ fixes $j$, contradicting §1 for $x$. Every factor involution fixing a block therefore preserves its factors individually.

## 3. A dihedral orbit

Choose a central involution $z\in A$ and suppose $j\ne i$ is a block not fixed by $z$. Choose a noncentral involution $x\in K$, available by Noncentral. They cannot be conjugate, since conjugation carries the attached block and its product along with the involution and one is central in its block product while the other is not. Thus
$$
                   r=xz\ \text{has order }2d,\qquad
                   v=r^d
$$
is an involution centralizing both. In particular $v$ fixes $i,j$.

If $d$ is odd, $zv$ is conjugate to $x$ as their product $rv$ has odd order. Since $zv$ fixes $i$, §1 forces its attached block to be $i$. Thus $zv$ is a factor involution in $i$. The element $v=z(zv)$ centralizes the mate of that factor, since $z$ is central in the whole product $AB$. Consequently $v$ is attached to $i$, forcing $x$ to fix $i$, impossible.

Suppose $d$ is even and let $\ell$ be the orbit length of $j$ under $\langle r\rangle$. Since $v$ fixes $j$ we have $\ell\mid d$. On this orbit $x$ sends $j^{r^h}$ to $j^{r^{-h}}$ by inversion of $r$. Thus $\ell$ is odd, as otherwise $x$ would fix a second block at $h=\ell/2$. The involution
$$
                              z'=x r^\ell
$$
is conjugate to $z=xr$ by a power of $r$ and fixes $j$. By §2 it preserves $K$ individually. Hence $(x z')^2=x x^{z'}$ belongs to $K$, or equivalently $r^{2\ell}\in K$. Since $\ell$ is odd and divides the even $d$, we have $v\in K$. By attachment this forces $z$ to fix $j$, again impossible.

We conclude that $z$ fixes every block. The kernel of the action on blocks is normal in $G$ and now nontrivial. Simplicity makes the action trivial, contrary to transitivity on at least two blocks. This proves the theorem.

The last orbit has length at most the number of blocks, bounded by the number of subgroups of $G$, and the power calculations use orders at most $|G|$. All the earlier reductions use finite actions, bounded subgroup searches, transfer and the explicit dependencies stated in their respective notes. These are paper proofs aimed at $I\Sigma_1$, with no claim of a compiled proof or of unconditional local B or recognition.
