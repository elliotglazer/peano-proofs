# The regular group of order five

Use [01](01-four.md)–[04](04-primitive.md), with $U_C$ abelian. Let $H$ be minimal escaping, $P=O_2(H)$, $A=U_H$, $F=A/Z$, $u=vZ$. Suppose the regular group of (16) has **order five**. The point stabilizer $T/P$ is cyclic of order two or four in $\mathrm{GL}_1(5)$, with sole involution $\tau$ acting by inversion.

## 1. The common eight

The five-point permutation module has a trivial line and an irreducible four-space, by the four nonzero weights of the cyclic five and their transitive doubling action. Both or just the latter can occur in $F$, and $\tau$ has displacement rank two on it. Apply [03 §2](03-distance.md#2-small-displacements-at-a-specified-local-action) to a shortest pair $A,A'$, with $H',P',Z'$ the other endpoint. Orient and mark the path so the initial edge group is $T$. The rank bounds give $r=r'=1$ since the Sylow quotient on either side is cyclic and the nonzero displacement rank is two.

The subgroup $E=[A,A']$ has order eight and contains $Z,Z'$. Indeed $[A\cap P',A']\le Z'$ is nontrivial by the rank two on $F$ and the single codimension of $A\cap P'$ in $A$. Interchange the roles for $Z$. Its image in $F$ is $[F,\tau]$, proving its order.

The group $P'$ moves $z$. In fact $E/Z'$ lies in the irreducible moving four-space at $H'$, and the commutation action of $P'$ there separates every nonzero vector. To check this, if $P'$ acted trivially there by commutation, take a Sylow five $R'$ of $H'$ and the four-dimensional group $[A',R']$. It would be centralized by $P'$, be disjoint from $Z'$ by odd averaging, and be $H'$-invariant since $R'P'/P'$ is normal in $H'/P'$ and every $H'$-conjugate of $R'$ is a $P'$-conjugate by Sylow conjugacy in $R'P'$. This is impossible since a nonzero $T'$-invariant elementary group inside $T'$ contains $Z'=\Omega_1 Z(T')$. The claim follows by irreducibility.

Now $T$ preserves $E$ because $E$ is the entire inverse image of $[F,\tau]$. Also $P'$ preserves $E$ by (2) at the other end. Thus $N_G(E)$ contains $T$ and moves $z$, so is in $M$ by (1). In (3) its image contains the pure transposition from $Q$ and its conjugate by an element moving $z$. As $S\le T$, this gives $c\in N_G(E)$ and $V\le E$. This is [the independent calculation (A3)](../T19-review/Abelian.md#1-constraints-from-the-neighboring-groups). The full permutation module cannot occur, since the marked vector $u\in[F,\tau]$ would have nonzero projection to the constant summand by spanning. Therefore
$$
   \dim F=4,\qquad
        E/Z=[F,\tau]=C_F(\tau),\qquad V\le E,\quad E^c=E . \tag{69}
$$

The last incident line $V'$ is the **same subgroup** as $V$. In fact the other marked Sylow group $T'$ preserves $E$ by the same displacement argument, so is contained in $M$ and has $\Omega_1 Z(T')=Z'\le V$ by Sylow conjugacy in $M$. The transported rotation $c'$ also normalizes $E$ by the same argument, so $V'=\langle Z',Z'^{c'}\rangle\le V$. These are two groups of order four. In particular
$$
                     A,A'\le S,\qquad A,A'\triangleleft S .
$$
Indeed $U_C$ is elementary, contains $V$ and is normal in $D\le C$, so is in $O_2(D)=S$. At the other end $C_G(V')=D$ too. Normality follows from $S\le T,T'$.

If $H/P$ is dihedral of order ten then $[E,N]\le Z$ by (69), where $N=T\cap D$. Since $E,N$ are $c$-stable, $[E,N]=1$. Yet $\Omega_1 Z(N)=V$ by the fixed-space argument of [03 §3](03-distance.md#3-the-active-refinement), contrary to $|E|=8$. Hence
$$
                H/P=5{:}4,\qquad |A|=32 .                 \tag{70}
$$

## 2. A chain of subspaces

The cyclic group $T/P$ acts regularly on four basis elements of $F$. Indeed the image is the deleted five-point module, and omitting the marked coordinate identifies it with the permuted space on the other four points. For a generator $\gamma$ the difference $\gamma-1$ is one nilpotent block of length four, as seen on the orbit basis over the binary field. The invariant subspaces are its kernel chain, since on a length-four cyclic block they are the ideals of the truncated polynomial algebra. Their inverse images in $A$ are
$$
                    Z<V<E<R_A<A .
$$
Each successive index is two. When $\gamma$ or $\gamma^{-1}$ acts, it sends a member of $A\setminus R_A$ by a displacement in $R_A\setminus E$, a member of $R_A\setminus E$ by one in $E\setminus V$, and a member of $E\setminus V$ by one in $V\setminus Z$. The involution $\tau=\gamma^2$ has the analogous rule with two steps. We use this also at the group $A_1=A^c$ with corresponding $Z_1=Z^c$ and the same $E,V$. Indeed $N$ is normal in $YT$, and $T=PN$, since $P$ moves $V$.

Put $L_Q=C_Q(A)$, so $Q/L_Q=F^*$ by the action into the dual from (2), the nonzero action on $V$ and irreducibility. Choose $b\in A'\setminus P$. It induces $\tau$ on $F$. We have
$$
    C_A(A')=C_{A'}(A)=E,\qquad
    [L_Q,b]\le E,\qquad
    [q,b]^2\in A\quad(q\in Q).                              \tag{71}
$$
The first assertion uses (69) and commutativity of the endpoint groups separately. Also $L_Q\le N\cap Q\le S$ as $Q\cap D\triangleleft D$. Since $A'\triangleleft S$ and $L_Q\triangleleft H$, $[L_Q,b]\le A'\cap L_Q\le E$. For $q\in Q\cap N$, $b^q\in A'$, hence $[q,b]^2=1$. Otherwise $q$ maps to the pure transposition modulo $S$ fixing $z$ in (3).

The other endpoint has its own local group $Y'T'$ inducing the full symmetric group on $V$ with all three pure transpositions modulo $S$. Indeed $c'$ and the image of $Q'$ supply this group by transporting (3), since $M=N_G(V')$ is unchanged and conjugation preserves the pure factor. Thus $q$ takes $A'$ to a neighbor on its line, as $S\le T'$ fixes $A'$. If adjacent labels commute, $b,b^q$ commute. If they do not, shortest distance is two and the pair is the initial adjacent pair, which can be marked by $A'=A^c$ after possibly replacing $c$ by $c^{-1}$. The commutator of the other two labels then also equals $E$ by $c$-invariance and cyclic transport. In either case the last assertion follows. This proof uses the actual neighbors of $A'$ without claiming that $A'$ itself is the initial neighbor in the commuting case.

## 3. A moving lift

The following calculation applies first with $P_*=Q$, $K_*=L_Q$, then with $P_*=P$, $K_*=C_P(A)$ once adjacency has been forced. Assume
$$
 \begin{gathered}
 P_*\triangleleft H,\quad A\le P_*\le P,\quad K_*=C_{P_*}(A),
 \quad P_*/K_*=F^*,\\
          [K_*,b]\le A,\qquad [q,b]^2\in A\quad(q\in P_*).
 \end{gathered}                                             \tag{72}
$$
There is an $R$-invariant subgroup $J_*\le P_*$ with
$$
       A\le J_*,\qquad J_*/A\simeq P_*/K_*=F^*,
       \qquad |J_*|=512,\qquad [J_*,K_*]\le A,             \tag{73}
$$
where $R$ is a Sylow five of $H$ chosen in $\langle b^H\rangle$.

**Working boundary.** The lift (73) and subsequent identification are unfinished here. No conclusion depending on (73) is asserted in the transfer audit.
