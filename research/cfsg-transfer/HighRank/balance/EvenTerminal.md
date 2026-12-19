# The large elementary subgroup at the first enlargement

**Lemma EE.** In [ED §§1–3](EvenField.md), the subgroup $V=V_2$ obtained in the first enlargement cannot be elementary abelian.

Only data proved through the *first* strict step of ED are needed. In particular this argument makes no assumption that the enlarged subgroup is Sylow globally.

## 1. Normalizing the elementary group

Suppose $V$ is elementary. Recall $q=2^n=r^2$, $n\ge4$, $r=2^{n/2}$, $f$ is even, $d=f_2$ divides $n$, $P=E\langle z\rangle$ is Sylow in $H=C_G(t)$, $E=\langle t\rangle S$, and $z^d=t^\epsilon$. We have
$$
       |V|=q^2,\qquad D_2=V\langle t\rangle,\qquad P_2=D_2 P,\qquad
                  [V,t]=C_V(t)=S .                               \tag{1}
$$
The map $v\mapsto[v,t]$ identifies $V/S$ with $S$. The actions of $z$ on the two spaces agree and are given by $\sigma:x\mapsto x^{2^{n/d}}$. No member of $V$ is conjugate to $t$ since $q^2>2qd=|H|_2$.

If $\epsilon=1$ then $P_2/V$ is cyclic of order $2d$. All conjugates of $t$ inside $P_2$ are in $tV$, whose only involutions are those of $tS=t^{D_2}$. This makes $P_2$ Sylow in $G$. In fact if a larger two-group normalized it, any member would send $t$ to a conjugate under $D_2$. Adjustment by $D_2$ would put it in the centralizer of $t$ in that larger group, which is already $P$. The cyclic transfer at $z$ of ED §5 now applies directly. Explicitly each coset cycle of length $a\mid d$ contributes the image of a conjugate of $z^a$ whose $(d/a)$-th power maps to $tV$ in $P_2/V$. Its exponent at $zV$ is $a$ times an odd integer, so precisely the fixed cosets contribute modulo two. This contradicts perfectness.

Hence $\epsilon=0$. Write
$$
         M=N_G(V)/C_G(V)\ \le\operatorname{GL}(V).
$$
We will use the same letters for $t,z$ in $M$. The centralizer $C_G(V)$ has Sylow two-group $V$. Otherwise take a $t$-invariant Sylow two-group $D$ there, which exists by parity and contains $V$. There is a nonidentity fixed coset in $D/V$. A representative has discrepancy with its $t$-conjugate in $C_V(t)=[V,t]$, so it can be corrected into $C_D(t)$. This gives $|C_D(t)|>q$. But $C_D(t)$ centralizes $S$ in $H$ and excludes $t$, so adjoining $t$ exceeds the two-part $2q$ of $C_H(S)$. This proves the assertion. In particular $D_2\cap C_G(V)=V$ and $P_2$ induces on $V$ the group
$$
             U=\langle t\rangle\times\langle z\rangle
                    \ \cong\ C_2\times C_d .
$$

We need the exact group centralizing $t$ in $M$:
$$
              C_M(t)=\langle t\rangle\times(T\rtimes\Gamma),
      \quad T=F^\times,\quad \Gamma\le\operatorname{Gal}(F/\mathbf F_2),
      \quad z\ \text{over }\sigma .                               \tag{2}
$$
First the image of $N_H(V)$ gives the entire centralizer. If $t^g$ induces the same map on $V$ as $t$, the two involutions belong to $\langle t\rangle C_G(V)$. We can take $t^g$ into the Sylow group $\langle t\rangle V$ there by conjugation in $C_G(V)$. The involutions in the coset $tV$ are conjugate under $V$ by (1). This proves surjectivity. Restriction to $S$ now gives $T\rtimes\Gamma$ by ED item 3 at level two. The kernel acts trivially also on $V/S$ by (1), so consists of shears and is elementary abelian. The two-part of $C_M(t)$ is $2d$, since $P$ maps onto $U$ and is already Sylow in $H$. Hence the kernel is precisely $\langle t\rangle$.

For the splitting, the inverse image of $T$ is the direct product of $\langle t\rangle$ and a unique odd copy of $T$ by coprime splitting. In the inverse image of the chosen pure field subgroup the central kernel $\langle t\rangle$ has cyclic quotient, so this preimage is abelian. It splits by the element $z$ of order $d$ and its odd-order subgroup. This proves (2), choosing the field complement to contain $z$.

Put $h=z^{d/2}$ and $Q_0=\langle t,h\rangle$. Each nonidentity member of $Q_0$ has fixed space of dimension $n$ on $V$. For $t$ this is (1). For the other two, each of $S$ and $V/S$ has fixed space of dimension $n/2$ under their common field involution there. Their sum bounds the fixed dimension from above, while any binary involution on a space of dimension $2n$ fixes at least $n$ dimensions.

## 2. Passing to a Sylow group of $G$

Take $R$ Sylow at two in $M$ containing $U$. Lift it to a Sylow two-group $D$ of $N_G(V)$ containing $P_2$, so $D/V=R$. We first verify that $V$ is characteristic in $D$.

Let $W$ be a normal elementary subgroup of $D$ of order $|V|$. Its image $J$ in $R$ is normal elementary, and $C_J(t)\le Q_0$ by (2) and $C_R(t)=U$. If $t\in J$ then $J\le Q_0$, while otherwise $C_J(t)$ has dimension at most one. An involution on a binary space fixes at least half its dimension. Thus $|J|\le4$ in either case. If $J\ne1$, it contains a nonidentity member of $Q_0$. This member fixes $W\cap V$ pointwise, but
$$
                  |W\cap V|\ge q^2/4>q,
$$
contrary to §1. Thus $W=V$. This proves the characteristic property, and normalizer growth makes $D$ Sylow in $G$.

We record precisely the fusion needed for transfer:
$$
        x\in D,\quad x\sim_G t
                   \quad\Longrightarrow\quad xV\in t^M\cap R .    \tag{3}
$$
In fact $x\notin V$, and $\langle x\rangle C_V(x)$ has rank at least $n+1$. This is the maximum in $C_G(x)$ by ED §1, so $|C_V(x)|=q$ and this elementary group $E_x$ is maximal in rank. As no member of $V$ is conjugate to $t$, the inner subgroup $S_x$ in these coordinates equals $C_V(x)$ by ED §2. Also $[V,x]=S_x$ by the dimension. Thus $\langle x\rangle V$ acts on $E_x$ by the full translation group on the affine coset $xS_x$. It is Sylow in the preimage of those translations in $N_G(E_x)$, by the order $2q^2$ from ED.

Choose a conjugation taking $t$ to $x$, adjusted by $C_G(x)$ to take $E$ to $E_x$. The subgroup $D_2$ goes to a Sylow subgroup of that same translation preimage. Adjust further in the kernel $C_G(E_x)$, which is possible since $\langle x\rangle V$ already maps onto all translations. The resulting conjugation takes $D_2$ to $\langle x\rangle V$, still sending $t$ to $x$. In each of these two groups $V$ is the unique elementary subgroup of its order. Any other would meet $V$ in index two and centralize an involution outside $V$, which fixes only $q$ members of $V$ by (1) or its counterpart for $x$. Consequently the conjugating element normalizes $V$, proving (3).

Call the members of $t^M\cap R$ marked. Each has centralizer in $R$ of order at most $2d$ and two-rank at most two by (2). A homomorphism $R\to C_2$ taking the nonzero value on all the marked members is impossible. Indeed compose with $D\to R$ and transfer at $t$. By (3) the odd number of fixed cosets contribute the nonzero value and all other cycles give zero. This contradicts perfectness. The rest of the proof establishes such a homomorphism or excludes the proposed configuration directly.

## 3. First transfer tests

If $R=U$, the only possible marks are $t,h,th$. For $d\ge4$, $h$ is an involutory square while $t$ cannot be a square even in $M$, since any square root centralizes $t$ and (2) has $t$ as a direct factor. Thus we can detect $t$ and kill $z$. For $d=2$ we may prescribe the nonzero value on any one or two of the three involutions. The only unresolved case with $R=U$ is therefore
$$
                 d=2,\qquad R=Q_0,\qquad R^\#\subseteq t^M .     \tag{4}
$$

Assume $R>U$. No central involution is marked. If $R$ has no normal elementary four, it contains a cyclic subgroup of index two by the elementary argument of [EA §3](EvenAffine.md). For clarity, a maximal abelian normal subgroup is cyclic since otherwise its elementary part contains an invariant plane, and it is self-centralizing by adjoining a central coset in any larger centralizer. For its order $2^a$ with $a\ge3$, the automorphism of exponent $1+2^{a-1}$ would lift to an involution after adjustment by that cyclic subgroup. The two involutions over this automorphism generate a normal four. Thus reduction of its automorphism action modulo four is faithful and the index is at most two. The orders at most four give this index bound immediately. The cyclic subgroup contains only one involution, which is central, so the quotient of order two detects every mark.

Let $Q$ be a normal elementary four in $R$. If it contains no mark then a marked member cannot centralize $Q$, since that would give a rank-three subgroup in its centralizer. The action on $Q$ therefore detects all marks, as a two-subgroup of $\operatorname{GL}_2(2)$ has order at most two.

If $Q$ contains a mark $x$, the orbit of $x$ in $Q$ has size at most two and is nontrivial. Thus $|R|/2=|C_R(x)|\le2d$. We get $|R|=4d$ and $C_R(x)$ is Sylow in $C_M(x)$. By conjugating inside $M$ we can take $x$ to $t$ and $C_R(x)$ to $U$, with the same problem for the conjugated $R$. Then $Q=Q_0$ because $Q\le U$. If $d=2$ the group $R$ has order eight and is nonabelian containing a four, hence dihedral. Equivalently a member outside $U$ exchanges two of its involutions, giving an element of order four by taking a product if necessary. The cyclic subgroup of order four again detects all marks by its index-two quotient.

## 4. The possible three directions for $d\ge4$

Suppose $d\ge4$, $|R|=4d$, and $Q_0$ is normal. For any $b\in R-U$ we have
$$
                  t^b=t h,\qquad z^b=t^\eta z^\alpha
$$
with $\eta=0,1$ and $\alpha$ odd, since $h$ is characteristic in $U$ and $t$ is moved.

Inside $C_M(Q_0)$ there is a unique cyclic subgroup of order $r-1$. It is
$$
                     T_0=\mathbf F_r^\times .
$$
Indeed (2) gives $C_M(Q_0)=\langle t\rangle\times(T_0\rtimes\Gamma)$. Restriction of its action on $S$ to $\mathbf F_r$ has kernel $Q_0$. On this subfield a scalar-field element with field part of order $a>1$ has order at most $a(r^{1/a}-1)<r-1$, since its $a$-th power is a scalar fixed by that field part. Thus a cyclic group of odd order $r-1$ acts by all scalars and lies in $T_0 Q_0$, giving uniqueness.

Consequently $b$ normalizes $T_0$. Its induced action is a field automorphism of $\mathbf F_r$ on these multipliers. To see this even though $b$ need not preserve $S$, observe that $V$ is a four-dimensional space over $\mathbf F_r$ on which $T_0$ acts as scalars. This follows by splitting $S$ off under the odd group $T_0$ and using (1) on the quotient. Conjugation by a binary linear normalizer thus induces a field automorphism on the algebra of all these scalars. In particular the action of $b$ on $T_0$ commutes with that of $z$, which has order $d/2$ there. Hence $\alpha\equiv1\bmod d/2$ and $\alpha^2\equiv1\bmod d$. Now $b^2\in U$ gives
$$
                      z=z^{b^2}=h^\eta z^{\alpha^2},
$$
forcing $\eta=0$. Write $\alpha=1+\delta d/2\bmod d$, $\delta=0,1$. Then
$$
           z_0=z t^\delta,\qquad Z=Z(R)=\langle z_0\rangle,
                  \qquad z_0^{d/2}=h,\qquad [t,b]=h .
$$
Indeed $z_0$ is fixed by $b$ and a central member must belong to $C_R(t)=U$. The quotient $R/Z$ is a four-group with three nonzero directions. As no marks are central, a functional on that quotient suffices unless every direction contains a mark.

Assume all three contain marks. Choose $b$ marked in one direction outside $U$, and $y$ marked in the other. Then $b^2=1$ and $y=b t z_0^{d/4}$ up to multiplication by $h$, since $(bt)^2=h$. Both $b$ and $y$ act on $T_0$ by field automorphisms of order dividing two. The automorphism of $z_0^{d/4}$ there has order two. Therefore exactly one of $b,y$ centralizes $T_0$.

On the other hand $N_M(R)$ is transitive on the three directions. To verify this, for either $x=b,y$ a conjugation taking $t$ to $x$ can be adjusted to take $U$ to $C_R(x)=\langle x,Z\rangle$, since both are full Sylow groups in the respective centralizers. It preserves $h$, the unique involution in the subgroup of $(d/2)$-th powers in either abelian group. In $C_M(h)/\langle h\rangle$ the group $R/\langle h\rangle$ is abelian Sylow, so fusion inside it is controlled by its normalizer by Sylow adjustment. The preimage of that normalizer normalizes $R$. Thus $t$ can be taken to either of $b,y$ modulo $h$, proving the transitivity.

Associate to each direction the unique cyclic subgroup of order $r-1$ in $C_M(x,h)$ for a marked representative $x$ of it. This is well defined by the preceding conjugations, and the two involutions in the same direction differ by $h$. The assignment is equivariant under $N_M(R)$ since it preserves $h$. For $t$ the subgroup is $T_0$, and exactly one of $b,y$ centralizes $T_0$, so exactly two directions receive the same subgroup. This contradicts transitivity on three directions, finishing this case.

## 5. A four-dimensional test in case (4)

Now $R=\langle t,h\rangle$ is Sylow in $M$ and all its involutions are conjugate. Its normalizer therefore cycles them, by abelian Sylow fusion. As in §4, $T_0$ is the unique cyclic subgroup of order $r-1$ in $C_M(R)$ and $V$ is a four-dimensional space over $\mathbf F_r$ with $T_0$ acting as scalars. Set
$$
               J=C_M(T_0),\qquad K=J\cap\operatorname{SL}_4(r).
$$
The normalizer of $R$ normalizes $T_0$ and acts semilinearly over $\mathbf F_r$, so it normalizes $K$. The determinant on $T_0$ is the fourth power, bijective, giving $J=T_0\times K$. In particular $R\le K$. In (2) the only field maps centralizing $T_0$ have order dividing two. Write $T_1$ for the cyclic subgroup of $T$ of order $r+1$. Thus
$$
           C_K(t)=T_1\rtimes R,\qquad C_K(R)=R .                 \tag{5}
$$
Indeed $T=T_0\times T_1$, $T_1$ has determinant one since its order is prime to $r-1$, and $h$ acts by inversion on $T_1$. Every nonidentity member of $T_1$ acts without nonzero fixed points on $V$ by its actions on $S$ and $V/S$.

We claim $O_{2'}(K)=1$. Otherwise this odd group is solvable by Part I. Take a nontrivial characteristic elementary abelian subgroup $A$ at an odd prime, using a last nontrivial derived subgroup and its prime-order part. The group $A$ is invariant under $N_M(R)$. It decomposes into simultaneous eigenspaces of the two commuting involutions in $R$ over its prime field, by the projections with denominator two. Its common fixed space is zero by (5). Cycling the three involutions therefore makes each of the other three eigenspaces nonzero. They are $C_A(x)$ for $x\in R^\#$, of dimension one as $C_A(t)\le T_1$. Each of the three lines acts without nonzero fixed points on $V$ for every nonidentity element, by conjugation from $T_1$.

Over $\mathbf F_{r^2}$ the three lines are simultaneously diagonalizable on the four-dimensional extension of $V$, since their prime order divides $r+1$. A simultaneous weight is nontrivial on all three lines. Conjugation by $R$ changes the signs of any two of its three exponents, giving four distinct weights. The $r$-power field map inverts all three values, since their orders divide $r+1$ and the matrices are defined over $\mathbf F_r$. This gives four further weights, disjoint from the first four since the prime is odd. The required eight dimensions are impossible. This proves the claim.

There is also no nontrivial normal two-subgroup of $K$. Its two-core would be contained in $R$ and invariant under the rotation, hence equal to $R$. This contradicts (5), since a nonidentity element of $T_1$ conjugates $h$ outside $R$.

It follows that $K$ is simple. Here are the details. A minimal normal subgroup is a product of isomorphic simple groups. This elementary fact follows by taking a minimal normal subgroup inside it and its distinct conjugates, which centralize each other and generate the given minimal normal subgroup. In the nonabelian case each factor has trivial center, so the product is direct and minimality inside it makes the factors simple. The abelian case is excluded by the two cores just considered. Every nonabelian simple factor has even order by Part I and cannot have a cyclic Sylow two-group by transfer. Thus there is one factor $B$, and it contains $R$ by the two-part. Its normalizer of $R$ induces a three-cycle since otherwise the abelian Sylow group would have trivial automizer, giving a normal odd complement. As $C_K(R)=R$ and the automizer in $K$ has odd order, $N_K(R)\le B$. Sylow conjugacy in $B$ now gives $K=B$.

By [III, Theorem 8.10](../../RankTwo/08-four-recognition.tex#L646) the simple group $K$ is $\operatorname{PSL}_2(l)$ with $l$ an odd prime power congruent to three or five modulo eight. Its involution centralizer has order $l-1$ or $l+1$, by the two eigenline stabilizer calculation [III, Lemma 8.1](../../RankTwo/08-four-recognition.tex#L23). By (5) this is $4(r+1)$, so $l\ge19$.

But a faithful representation of this group in characteristic two has dimension at least $(l-1)/2$. To see it, restrict to the upper translation group of order $l$ and split its commuting odd-order matrices over a finite extension containing the roots of unity at its characteristic prime. At least one nonprincipal weight occurs by faithfulness. The diagonal group gives all square multipliers on translations. It acts freely on such weights, since subtracting the identity from a nonidentity multiplier on translations is onto. Thus at least $(l-1)/2\ge9$ weights occur in dimension four, the final contradiction.

This proves EE. The field extension for the last weight test may be obtained by adjoining roots of the polynomial at a single odd prime, or by using an extension whose degree is bounded by that prime minus one. That prime is at most $l\le4(r+1)+1$. The earlier weight count needs only $\mathbf F_{r^2}$. The remaining arguments use finite group actions, transfer and comparisons of explicitly bounded subgroup orders. The only simple-group recognition input is III, Theorem 8.10 for the just verified simple group with elementary Sylow four.
