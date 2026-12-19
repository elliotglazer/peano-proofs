# B5 · Higher-order interchanges in the paired case

Continue the even-centre situation of [EvenPairs](EvenPairs.md). For an individual crossing between $i=\{A,B\}$ and $j=\{K,L\}$ we compare the full stabilizer with the subgroup preserving both factors. We prove that any remaining example has a crossing with interchanges in **both directions** and equally large intersections, all proper in the corresponding Sylow groups.

## 1. Orders and a comparison on involutions

As in EvenPairs §2 write $U_K=K\cap N_i^\circ$ and $P_K$ for the Sylow subgroup chosen simultaneously with the other three. Set $M_K=K\cap N_i$. Choose $H_K$ Sylow in $M_K$ containing $P_K$ and invariant under $P_A P_B$. This is possible since the actor normalizes both $M_K,P_K$, by taking a Sylow group containing the actor and $P_K$ in the semidirect product. Then choose $S_K$ Sylow in $K$ containing $H_K$ and invariant under the same actor. Do likewise in the other three factors. The index $[H_K:P_K]$ is one or two, and all involutions of $H_K$ lie in $P_K$ by EvenPairs §2. We say $K$ interchanges if the index is two.

For $w\in H_K-P_K$ and $a\in P_A$ the difference $[a,w]$ belongs to $P_K$, since $a$ preserves $H_K$ and $a^w\in B$. As $P_K$ centralizes $P_A$ this proves $P_A$ abelian. Also $P_A^w\le P_B$. Indeed $P_A^w\le B\cap N_j^\circ$ and centralizes $P_B$ since $a^w=a[a,w]$, so it is contained in that Sylow subgroup. The same argument in reverse gives equality. If $a\in P_A\cap Z(A)$ then $[a,w]\in P_K$ centralizes $A$, so is trivial by attachment. Conversely any element fixed by $w$ lies in $A\cap B$ and is central in $A$.

If $H_K<S_K$, choose
$$
             t\in N_{S_K}(H_K)-H_K,\qquad t^2\in H_K,\qquad
             [t,P_A P_B]\le H_K
$$
by parity on the involutions of the normalizer quotient. The map $a\mapsto[t,a]$ takes $P_A$ injectively into $H_K$ as a set. Equality of two values gives a quotient centralizing $t$ and, if nontrivial, puts $t$ in $M_K$ by attachment, impossible. If $H_K=P_K$, this is a homomorphism into $Z(P_K)$ as in Crossings §2, so $P_A$ is abelian in this situation too.

No $P_A$ can be full Sylow in $A$. Otherwise $H_K,H_L$ have full Sylow order by the injection. Neither can interchange since that would make $P_A$ abelian, contrary to the nontrivial central 2-part and transfer. Thus $P_K,P_L$ are full Sylow. Repeating in reverse gives four full Sylow subgroups, impossible by Paired. It follows that **all** the $P$ groups are abelian. Indeed if $K$ interchanges we have seen this for $P_A$, and otherwise $H_K=P_K<S_K$ gives it by the injection.

If $H_K<S_K$, restrict the map for $t$ to $E_A=\{a\in P_A:a^2=1\}$. It maps into $E_K$ and is an injective homomorphism there. To see this, let $1\ne a\in E_A$. If $[t,a]$ induces an interchange on $i$, so does $a^t$ since $a\in A$ and $[t,a]=(a^t)^{-1}a$. This is impossible for noncentral $a$ by [Paired §1](Paired.md), since then $a^t$ is a noncentral factor involution. For central $a$ the whole $H_K$ fixes $a$ as proved above, so $[t,a]$ is an involution and cannot interchange by EvenPairs §2. Thus $[t,a]\in P_K$ for all $a\in E_A$, and the actor centralizes this range, proving the assertion.

If $H_K=S_K$, all involutions of $S_K$ lie in the abelian $P_K$ and $E_K$ has the full 2-rank of $K$. Hence $|E_A|\le|E_K|$ also in this case. In both directions we obtain
$$
              |E_A|=|E_B|=|E_K|=|E_L|.
$$
In particular each of the available injections on involutions is onto. Also $|P_A|\le |H_K|\le 2|P_K|$ in all cases, and conversely for opposite factors.

## 2. Bidirectional interchanges

Suppose first $|P_A|=|P_K|$. If $H_K=P_K$, the hypotheses (1) of EvenPairs §3 hold with $S=S_K$, $P=P_K$, $Y=P_A$. Indeed a nontrivial fixed element in the actor forces the centralizer in $K$ into $M_K$ by attachment. Also the injection in §1 is an isomorphism in this case. EvenPairs §§3.1–3.2 force $P_K,P_A$ elementary abelian and $r=e$ in that calculation. In particular every sum $a+k$ of nonzero members of $P_A,P_K$ is conjugate to $a$ by a member of $K$, using additive notation.

We must have $H_A<S_A$. Otherwise its elementary subgroup $P_A$ has index two and every outside element has order four since there are no interchanging involutions. Transfer $S_A\to S_A/P_A$ to $A$ at an outside element. Every odd-length cycle contributes the nontrivial value since a conjugate of an odd power has order four and cannot belong to $P_A$. Every even cycle contributes identity since the image of the corresponding power is identity or an involution. This contradicts perfectness.

Thus choose $t\in N_{S_A}(H_A)-H_A$ as in §1, with $k^t=k+f(k)$ for a linear isomorphism $f:P_K\to P_A$. The group $P_A$ is characteristic in $H_A$ since it consists of all elements of square one there. For fixed $k\ne0$, conjugating each $k+a$ by $t$ gives $k+f(k)+a^t$. For $a\ne0,f(k)^{t^{-1}}$ this is conjugate to $f(k)+a^t$ by the preceding paragraph. Thus the permutation $a\mapsto f(k)+a^t$ carries the conjugacy class of $a$ to itself whenever neither entry is zero. More directly, varying $k$ for a fixed nonzero $a$ shows every nonzero member of $P_A$ is conjugate to $a$. Also $k^t=k+f(k)$ is conjugate to $f(k)$, so all nonidentity elements of $P_K$ are conjugate to these. They must all be central in their respective factors by transport of the attached block and its centre. This gives precisely the centrality needed in EvenPairs §3.3, which now proves impossibility in this one direction. Therefore for equal orders both $A,K$ interchange.

Suppose instead $|P_A|>|P_K|$. Then $|P_A|=2|P_K|=|H_K|$ and $H_K<S_K$ by §1. For $t$ of §1, the map $a\mapsto [t,a]$ from $P_A$ is now onto $H_K$. Put $i'=i^t$, distinct from $i$ since $t\notin M_K$. We have $P_A^t\le N_i$, with an element interchanging $A,B$. This is a crossing because every involution of $P_A^t$ preserves $A,B$ individually by the restriction to $E_A$. Since $t^2\in H_K$, the element $t$ interchanges the blocks $i,i'$. It therefore takes the stabilizer intersections for $A$ with $i'$ onto the corresponding ones for $A^t$ with $i$, giving equal orders. Both of these factors interchange by the equal-order conclusion. The reverse strict inequality is treated by exchanging the two blocks.

Thus some crossing has two opposite interchanging factors. In such a crossing $|P_A|=|P_B|$ and $|P_K|=|P_L|$ by the interchange calculation of §1. If the two orders differ use the last construction to pass to a pair with equal orders. We henceforth take such a crossing and two opposite interchanging factors $A,K$ with $|P_A|=|P_K|$.

## 3. Commutators of the interchanging elements

Take $u\in H_A-P_A$, $w\in H_K-P_K$. We have
$$
 [u,w]=u^{-1}u^w,\qquad [u,w]^{-1}=w^{-1}w^u .
$$
The two terms in each of these products commute, belonging to distinct factors of a block. Consequently
$$
              [u,w]^2=[u^2,w]\in K,\qquad
              [u,w]^{-2}=[w^2,u]\in A ,
$$
since $u^2\in P_A$ normalizes $K$ and $w^2\in P_K$ normalizes $A$. The intersection $A\cap K$ is odd, and the commutator has 2-power order by the commuting factor expression. Therefore $[u,w]^2=1$ and $u^2,w^2$ are central in their own factors by §1. Each is nonidentity since no involution interchanges.

Write $C_A=P_A\cap Z(A)$ and $C_K=P_K\cap Z(K)$. Define
$$
          \delta_A(p)=p^{-1}p^w\quad(p\in P_A),\qquad
          \delta_K(v)=v^{-1}v^u\quad(v\in P_K).
$$
These are homomorphisms into $P_K,P_A$ respectively since the two Sylow intersections commute and are abelian. They have kernels $C_A,C_K$. Directly, since $p^w\in B$ commutes with $u$ and $v^u\in L$ commutes with $w$,
$$
        \delta_K\delta_A(p)=p(p^u)^{-1},\qquad
        \delta_A\delta_K(v)=v(v^w)^{-1}.                 \tag{2}
$$
Also $p p^u\in C_A$ since $(up)^2,u^2$ are central. Thus conjugation by $u$ inverts $P_A/C_A$, with the same result for $w$ on $P_K/C_K$.

For every $p\in P_A-C_A$, we have $C_A^{\rm group}(p)\le M_A$, where the left side denotes the centralizer inside the whole factor $A$. Indeed $\delta_A(p)$ is a nonidentity 2-element of $K$, and every member of $A$ centralizing $p$ centralizes $p^w\in B$ as well, hence centralizes $\delta_A(p)$. In particular
$$
              C_{S_A}(p)\le H_A\qquad(p\in P_A-C_A).     \tag{3}
$$
The same facts hold in $K$.

## 4. The full stabilizer cannot be Sylow in the factor

Suppose $H_A=S_A$. Then $H_K=S_K$ by equal orders. Both are abelian-by-two with no involution in the outside coset. In $S_K$ we have $S_K'=[P_K,w]$, inverted by $w$. The 2-part of $Z(K)$ lies in this derived subgroup by transfer. Thus $w^2$, already known to be nonidentity and central in $K$, has order two. This holds for every outside member, so all have order four. Likewise for $S_A$.

Some conjugate $p$ of $w$ in $K$ belongs to $P_K$. Otherwise transfer from $S_K$ to $S_K/P_K$ at $w$ is nontrivial on $K$, since conjugates of odd powers lying in $S_K$ are all outside and every involution belongs to $P_K$. Hence $p^2=w^2$. This implies $p^w\ne p$ since otherwise $wp^{-1}$ is an interchanging involution.

Put $c=\delta_K(p)$. Since $p^2$ is central it is killed by $\delta_K$, and (2) gives $\delta_A(c)\ne1$. Thus $c$ is an involution noncentral in $A$. But it is central in $S_A$, since $p^{u^2}=p$ and $c^u=c^{-1}=c$. The automorphism on $S_A$ induced by $p$ fixes $P_A$ pointwise and multiplies each outside element by $c$.

Here is why this prevents the same transfer conclusion in $A$. Write $F$ for the elements killed by two in $Z(S_A)$. We claim that any conjugation in $A$ between two members of $S_A$ whose squares belong to $Z(A)$ preserves membership in $P_A$.

Use the fusion decomposition of [Paired §2](Paired.md). It suffices to handle normalizers of fully normalized subgroups $D$ of $S_A$ containing $F$. Indeed for any fully normalized $D$ missing $F$, the centralizer in $S_A$ is Sylow in the centralizer in $A$, so the normalizer action on $D$ extends after adjustment to the strictly larger $D C_{S_A}(D)$ as in Crossings §6.1. At every stage the square of our element is unchanged by conjugation since it is central in $A$.

If $D\le P_A$ the claim for its normalizer is immediate. Otherwise $F$ is characteristic in $D$, since all involutions lie in $P_A$ and to commute with an outside element of $D$ they must commute with $u$, so $F$ is precisely the elements killed by two in $Z(D)$. Conjugation by $p$ preserves $D$ by the formula using $c\in F$, and acts trivially on $F$ and $D/F$. Such additions form a normal 2-subgroup of $\operatorname{Aut}(D)$, by identifying them with maps from $D/F$ to $F$. The action of $p$ also normalizes the group $X$ of automorphisms induced on $D$ by $N_A(D)$ since it normalizes $A,D$. Hence its commutator with any member of $X$ belongs to a normal 2-subgroup of $X$ and is induced by a member of $N_{S_A}(D)$ by full normalization.

If $n\in N_A(D)$ sends $x\in D\cap P_A$ to an outside element, with $x^2\in Z(A)$, comparison of the action of $p$ on $x$ with its action on $x^n$ transported back gives a commutator moving $x$ by $c^{n^{-1}}$, noncentral in $A$. Yet every member of $S_A$ fixes $x$ modulo $Z(A)$ by the inversion formula of §3. This contradiction, also applied to the inverse conjugation, proves the claim.

Transfer to $S_A/P_A$ at $u$ is now nontrivial on $A$, exactly as in the first paragraph for $K$. This contradiction proves $H_A<S_A$ and $H_K<S_K$.

## 5. Action on the two elementary subgroups

Write $E_X=P_X[2]$, $Z_X=C_X[2]$ for $X=A,K$, with the subscript on $C_X$ used as in §3. Write $e=\dim E_A=\dim E_K$. On the elementary abelian group
$$
                     V=E_A\oplus E_K
$$
use additive notation. This sum is direct by attachment. We have $E_B=\{a+\delta_A(a):a\in E_A\}$ and $E_L=\{k+\delta_K(k):k\in E_K\}$. In particular $V\cap B=E_B$ since $V\cap B$ is disjoint from $E_K$ outside zero, and likewise $V$ intersects each of the four factors in its indicated elementary group.

For any nonidentity $z\in C_A$ we have
$$
                          C_K^{\rm group}(z)=M_K.            \tag{4}
$$
Indeed the centralizer is contained in $M_K$ by attachment. Each member of $U_K$ acts on $A$ and preserves the 2-part of its centre. Its commutator with $z$ therefore belongs both to this 2-group and to $K$, hence is trivial. Also $w$ centralizes $C_A$ by §1, proving (4). The reciprocal assertion holds as well.

Choose $t\in N_{S_K}(H_K)-H_K$ as in §1, so $t^2\in H_K$, and put $f(a)=[t,a]$ for $a\in E_A$. This is an isomorphism $E_A\to E_K$ by §1. Since $t$ centralizes $L$, it fixes $k+\delta_K(k)$ for all $k\in E_K$. Thus it preserves $V$ and acts there by
$$
          a^t=a+f(a),\qquad k^t=k+f\delta_K(k).
$$
Squaring the first formula gives $a^{t^2}=a+f\delta_K f(a)$. Since $H_K$ fixes $Z_A$, this proves $f(Z_A)\le Z_K$. The converse dimension bound follows by exchanging factors. Consequently
$$
                    f(Z_A)=Z_K,\qquad
                    \dim Z_A=\dim Z_K=c\ge1 .              \tag{5}
$$

Suppose $e>c$. Then $t^2\notin P_K$, since $f\delta_K f$ is nonzero. Hence $f\delta_K f=\delta_A$ on $E_A$. Identify $E_K$ with $E_A$ via $f$ and denote both restrictions of the two $\delta$ maps by $D$. The operators of $t,u$ on $V$ are
$$
      t:(a,k)\mapsto(a,k+a+Dk),\qquad
      u:(a,k)\mapsto(a+D^2a+Dk,k),
$$
by (2). We have $D^3=0$, since $u^2$ centralizes $E_K$ and applying $u$ twice to $(0,k)$ adds $D^3k$ to the first coordinate.

The element $u$ stabilizes the block $i^t$. In fact it fixes the nonzero elements of $(Z_A)^t$ by (4)–(5). If it preserved the factor $A^t$, it would preserve $V\cap A^t=\{(a,a)\}$, so $D+D^2=0$ contrary to nilpotence and $D\ne0$. Thus it takes this space onto
$$
              V\cap B^t=\{(b,(1+D+D^2)b)\}.
$$
Computing the image of $(a,a)$ gives $(1+D+D^2)^2=1$, so $D^2=0$. In particular
$$
              \delta_A(E_A)\le Z_K,\qquad
              \delta_K(E_K)\le Z_A,\qquad e\le 2c.          \tag{6}
$$
The same inclusions hold trivially if $e=c$.

## 6. The noncentral case forces a cyclic or quaternion quotient

Assume $e>c$. In view of (2) and (6), $H_A$ centralizes $E_A$ pointwise. More precisely $C_{S_A}(a)=H_A$ for each $a\in E_A-Z_A$ by (3). Since $E_A$ consists of all elements killed by two in $H_A$, we get
$$
              T=N_{S_A}(H_A)=N_{S_A}(E_A),\qquad
              C_{S_A}(E_A)=H_A .
$$
Every member of $E_K$ centralizes $E_A$ and normalizes $S_A$, hence normalizes $T$ and acts trivially on $T/H_A$. The argument of §1 on involutions now applies to **every** $s\in T-H_A$. It only used $[s,E_K]\le H_A$ and $s\notin M_A$. Thus $k^s=k+f_s(k)$ with $f_s:E_K\to E_A$ an isomorphism. Every such $s$ with $s^2\in H_A$ satisfies $s^2\notin P_A$ by the square calculation of §5, which again only needs this restriction to involutions.

No element of $T/H_A$ has order four. Otherwise the actions of a representative $s$ and its square would have the same fixed space $Z_A$ in $E_A$, by (3). But a nonidentity operator of 2-power order on a binary vector space has strictly larger fixed space for its square. Indeed the difference from identity is nilpotent and its kernel grows strictly on squaring. Hence $T/H_A$ is elementary abelian.

We have $P_A=C_{H_A}(E_K)$ since the interchange by $u$ acts nontrivially on $E_K$. Each $s\in T$ takes $E_K$ to a subgroup of $E_K+E_A$ projecting onto $E_K$, while $E_A$ centralizes $H_A$. This proves $P_A\triangleleft T$. The group $T/P_A$ has a unique involution since each member outside $H_A$ has square in $H_A-P_A$. It has exponent four since $H_A/P_A$ has order two. Thus it is cyclic of order four or quaternion of order eight by [B3's rank-one argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B3/RankOne.md).

Every involution of $T$ belongs to $E_A$, so $E_A$ is characteristic in $T$. Thus $N_{S_A}(T)\le N_{S_A}(E_A)=T$ and normalizer growth proves $T=S_A$. This proves for **each** of the two opposite factors
$$
             S_A/P_A\cong C_4\ \text{or}\ Q_8,\qquad
             \{s\in S_A:s^2=1\}=E_A .                     \tag{7}
$$
In fact the 2-part of $Z(A)$ equals $C_A$. By (3) it lies in $H_A$, and by transfer in $S_A'$. In the cyclic case this puts it inside $P_A$. In the quaternion case suppose $v\in H_A-P_A$ central in $A$. For each $t\in S_A-H_A$, write $t^2=vp_t$ with $p_t\in P_A$. Then $p_t$ commutes with $t$ and must be central in $A$ by (3). Hence every such $t$ has central square. Choose $s,t$ projecting to generators of $Q_8$. The three elements $s,t,st$ have central squares, so $[s,t]$ is central and its square $[s^2,t]$ trivial. But $[s,t]\in H_A-P_A$ by the quaternion quotient, impossible. This proves the assertion in all cases.
