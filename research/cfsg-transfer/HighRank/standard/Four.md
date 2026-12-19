# Four-groups in the centralizer of a standard component

## 1. Result and scope

Let $G$ be finite nonabelian simple and $L$ a quasisimple subgroup. Here quasisimple means perfect with nonabelian simple central quotient. Put $C=C_G(L)$ and $N=N_G(L)$. Assume

* $N_G(C)=N$,
* $C\cap C^g$ has odd order for $g\notin N$,
* no conjugate of $L$ commutes with $L$,
* $r_2(C)\ge2$.

Use right conjugation. Index the conjugates $L_i$ by the points $i$ of $\Omega$, and write $C_i,N_i$ for their centralizers and normalizers. Let $D_i$ be the involutions of $C_i$ and $D$ their union. We call a member of $D_i$ attached to $i$. It has exactly one attachment, and its whole centralizer fixes $i$. There is more than one point, since otherwise $L=G$.

**Theorem F.** Suppose that $L$ has a noncentral involution. At least one of the following holds.

1. There are distinct $i,j$ and a four-group $U\le C_i\cap N_j$.
2. Every member of $D_i$ is in $Z(L_i)$, for each $i$. Put $V_i=Z(L_i)[2]$. The group $N_i$ controls all $2$-fusion and is of odd index, $V_i^\#$ is a single orbit under $N_i$, and for each noncentral involution $a\in L_i$ the whole coset $aV_i$ belongs to $a^{N_i}$. In particular $r_2(Z(L_i))\ge2$. If $c=|V_i|-1$, then there is an integer $f>1$ with
   $$
       f\equiv1\pmod{c+1},\qquad |\Omega|=f(1+c(f-1)).
   $$
   Every noncentral involution of a component fixes exactly $f$ points.

Under $|\operatorname{Out}(L/Z(L))|<|L/Z(L)|$, in case 1 the action of $U$ on $L_j$ is faithful and
$$
                 \langle C_{L_j}(u):u\in U^\#\rangle < L_j.        \tag{1}
$$
In particular a standard component with central $2$-rank at most one must admit this exceptional four-group action.

The theorem makes no assumption about odd cores of involution centralizers. The additional noncentral involution hypothesis holds for the components of rank at least two in the conditional B5 reduction, by [Noncentral](../../B5/Noncentral.md). For an alternating simple component it is immediate. The estimate on outer automorphisms is used only after case 1 has been obtained. The separation alternative in case 2 remains conditional on its displayed restrictions. No nonexistence assertion for it is needed for the alternating simple component.

## 2. Commuting involutions with different attachments

Suppose case 1 fails. We prove that different attachments always give products of odd order.

First take commuting $t\in D_i$ and $u\in D_j$, with $i\ne j$. Then $u\in N_i$ and $t\in N_j$. Choose a Sylow $2$-subgroup $P$ of $C_i$ containing $t$ and normalized by $u$. Indeed, in $C_i\langle u\rangle$ take a Sylow group containing $\langle t,u\rangle$ and intersect with $C_i$. Since $C_P(u)\le C_i\cap N_j$, this fixed subgroup $R$ has just the one involution $t$. It is proper in $P$, by the rank assumption. The cosets of $R$ in $P$ are permuted by $u$ and their number is even. Besides the trivial coset there is therefore another fixed coset $xR$. Thus $x^{-1}x^u$ is a nonidentity member of $R$, inverted by $u$ and fixed there. It equals $t$, so $u^x=tu$. Consequently the product of **any** commuting pair with different attachments belongs to $D$.

In particular the three commuting involutions $t,u,tu$ are mutually conjugate by applying the calculation in both directions. Also an attached involution lying in $L_i$ must be central in $L_i$. Otherwise its attachment would be elsewhere and the whole $C_i$ would normalize the component there.

First suppose $Z(L_i)$ has odd order. In $H=L_i\langle u\rangle$ a normal odd subgroup $B$ satisfies $B\cap L_i\le Z(L_i)$ by quasisimplicity. The involution $u$ acts nontrivially on $L_i$ by uniqueness of attachment. It cannot be central modulo $O(H)$, since otherwise $[u,L_i]\le O(H)\cap L_i\le Z(L_i)$. An automorphism on a perfect group having only central displacements is trivial, since the displacement map is a homomorphism into the center. The isolated-involution theorem [III.1, theorem r01:isolated](../../RankTwo/01-isolation.tex) gives $h\in H$ such that $u'=u^h\ne u$ and $[u,u']=1$. We can take $h\in L_i$ since $H=\langle u\rangle L_i$. Now $uu'\in L_i$ is an involution. If $u'$ has attachment $j$, the product is attached there as well. Otherwise it is attached by the first paragraph. Both options contradict odd center.

Suppose instead $V_i=Z(L_i)[2]\ne1$. The action of $u$ on $V_i$ fixes an involution. Since $C_{C_i}(u)\le C_i\cap N_j$ has $2$-rank one, its fixed involutions in $V_i$ consist of $t$ alone. Indeed $t$ commutes with $V_i$. Thus in every commuting pair across points both members are central in their own components.

In fact then every attached involution is central in its own component. Suppose some $b\in D_i$ lies outside the component and choose any $y\in V_j^\#$ for any $j$. The two cannot be conjugate by transport of attachments. Hence $by$ has even order $2e$. Its involution power $w$ centralizes both. The involution $bw$ is conjugate to $b$ or to $y$ by the elementary dihedral calculation, so is attached. Since it commutes with $b$, its attachment is $i$. Therefore $w=b(bw)\in C_i$, and $y$ fixes $i$. Such a $b$ exists at each point by transitivity, so $y$ fixes every point. The kernel of the action is trivial by simplicity, a contradiction.

We now have $D_i=V_i^\#$ and $\dim V_i\ge2$. An involutory linear action in characteristic two has fixed dimension at least half the dimension, since the square of its difference from the identity vanishes. Thus $|V_i|=4$ and $u$ transposes two nonzero vectors. Choose $x\in V_i$ with $u^x=ut$. Similarly $t$ interchanges two nonzero vectors of $V_j$.

Apply III.1 now to $H/\langle t\rangle$ for $H=L_i\langle u\rangle$. The element $t$ is central in $H$. The same displacement argument as before shows that $u$ cannot be central modulo the preimage of the odd core. Indeed that preimage has central intersection with $L_i$, since $L_i/\langle t\rangle$ is quasisimple. Consequently some $u'=u^h$ with $h\in L_i$ is distinct from $u$ modulo $\langle t\rangle$ and commutes with it there. If $u'$ commuted with $u$ exactly then $uu'$ would be attached by the preceding argument and so in $V_i$. It would be fixed by $u$ and therefore equal to $t$, contrary to the choice of $h$.

It follows that $r=uu'\in L_i$ satisfies $r^2=t$. Conjugation by $u$ inverts $r$, so $u^r=ut$. Therefore $rx$ centralizes $u$ and $(rx)^2=t$ as $x$ is central in $L_i$. But $C_G(u)\le N_j$ acts on the three nonzero elements of $V_j$ and a square cannot induce a transposition there. This contradiction eliminates the last commuting pair.

## 3. What separation implies

Assume for this section that no two members of $D$ with different attachments commute. If $s,t\in D$ have different attachments and $st$ has even order $2e$, let $w=(st)^e$. It is an involution commuting with both. The reflections $sw,tw$ are each conjugate to one of $s,t$ in the dihedral group. This follows from $s^{(st)^d}=s(st)^{2d}$. Thus $sw$ is attached to the point of $s$, and $tw$ to the point of $t$, by the no-commuting assumption. This puts $w$ in both centralizers $C_i,C_j$. Hence
$$
              |st|\ \text{is odd whenever }s\in D_i,\ t\in D_j,\ i\ne j.   \tag{2}
$$
An attached involution fixing a point there normalizes its $C_i$ and fixes an involution of $C_i$ by parity, so its attachment must be that point. It therefore fixes exactly one point.

If $P\le N_i$ is a $2$-group, it centralizes a member of $D_i$ by parity on that odd-sized set. Suppose $P^g\le N_i$ and $i^g\ne i$. Choose $s\in D_i$ centralizing $P$, and $t\in D_i$ centralizing $P^g$. Then $s^g,t$ are conjugate inside $C_G(P^g)$ by (2). Adjusting $g$ by this conjugation gives an element of $N_i$ inducing exactly the same map on $P$. Also if $P$ is Sylow in $N_i$, then the elements in $D\cap P$ form a nonempty subset of $D_i$, so $N_G(P)\le N_i$. The normalizer condition in a $2$-group proves the odd index assertion.

Fix $a\in L_i$ a noncentral involution. For every $j$ and $y\in D_j$, $a$ and $y$ are not conjugate, since $a$ fixes $i$ and is outside $D_i$. Put $|ay|=2e$, $w=(ay)^e$. If $e$ is even then $yw\in D$ by dihedral conjugacy and it commutes with $y$, forcing $w\in C_j$. As $a$ centralizes $w$, this gives $a\in N_j$, hence $a\in L_j$ by fusion control applied after transporting $i$ to $j$. This makes $a,y$ commute. In fact for any such $a$ fixing $j$ the same reasoning with fusion control gives $a\in L_j$.

Choose $y$ that does not commute with $a$, possible since $D$ generates $G$ by simplicity. Thus $e$ is odd, $wy$ conjugate to $a$, and $aw\in D$. The point $k$ of $aw$ is fixed by $a$ and $w$. It differs from $j$, since otherwise $a$ centralizes $y$. Since $wy\in N_j$, fusion control gives $wy\in L_j$. For every $b\in D_j$ commuting with $y$, the element $w=(wy)y$ commutes with $b$. By (2) such $b$ is conjugate to $aw$ in $C_G(w)$. Thus $wb$ is conjugate to $a$, and its membership in $N_j$ forces $wb\in L_j$.

In $C_j$ every involution $y$ is in a four. In a Sylow group containing $y$ take a different central involution if available, and if $y$ is the unique central involution take any other involution there. Choose $b$ in that four different from $1,y$. We have $wb,wby\in L_j$, so $y\in L_j$. It now belongs to $Z(L_j)$, hence centralizes $C_j$. The result for all $b$ gives $D_j=V_j^\#$, where $V_j=Z(L_j)[2]$. This holds at all points. By (2) any two members of $D_j$ are conjugate through a member of some $D_k$, and the conjugacy must preserve the attachment. Thus $N_j$ is transitive on $V_j^\#$.

For every noncentral involution $a\in L_i$, we have found a noncentral involution $w\in L_j$ such that $w V_j^\#$ is entirely in $a^G$. If $w$ is missed by $a^G$, then $w^G$ meets $wV_j$ only in $w$. Applying the same argument with $w$ in place of $a$ gives a coset having $c$ members of $w^G$. Transporting one of these members to $w$ by conjugation carrying its point to $j$ carries the whole coset onto $wV_j$, contradictory since $c\ge3$. Here the required transport follows by first moving the point and then using fusion control. Thus $wV_j$ is all in the class. Transporting back gives $aV_i\subseteq a^{N_i}$.

## 4. Counting the residual fixed sets

Let $\Omega_a$ be the fixed points of $a$, with $|\Omega_a|=f$. Since $V_i$ acts freely outside $i$ and centralizes $a$, $f\equiv1\pmod{c+1}$. For each $k\in\Omega_a$, $a$ belongs to $L_k$ and is noncentral in it. For $t\in V_k^\#$ the fixed set of $at$ has size $f$ by the full-coset assertion. Its intersection with $\Omega_a$ is exactly $\{k\}$ since $t$ has a unique fixed point.

Each $j\notin\Omega_a$ occurs in exactly one of these sets with $k$ removed. Existence follows by taking $y\in D_j$ and using $w=(ay)^e$, $t=aw$ above. For uniqueness, if $at$ fixes $j$ then $at\in L_j$ by fusion control and centralizes $y$. So $ay=(at)(ty)$ is a product of a commuting involution and an odd-order element by (2), forcing $at$ to be the involution power of $ay$. This determines $t$ and $k$. Thus $|\Omega|-f=fc(f-1)$. Since $|\Omega|>1$, $f>1$. The right side gives strict increase in $|\Omega|$ as a function of $f$, so $f$ is independent of $a$.

## 5. A restriction on four-group actions

In case 1, $U$ acts faithfully on $L_j$ since $C_i\cap C_j$ has odd order. Each $C_{L_j}(u)$ lies in $N_i$. If they generate $L_j$, its projection on $\operatorname{Aut}(L_i)$ is nontrivial and its kernel is central by quasisimplicity. The kernel of $\operatorname{Aut}(L_i)\to\operatorname{Aut}(L_i/Z(L_i))$ is trivial by the perfect-group displacement argument. The projected group has size at least $|L_i/Z(L_i)|$ and hence meets the inner automorphisms nontrivially under the outer order hypothesis. The intersection is normal in the projected quasisimple group, so if it is proper, the quotient by it still has size at least $|L_i/Z(L_i)|$, impossible. Therefore the projection is the entire inner group. The group $U$ acting on $D_j$ fixes some member $t$ by parity. Thus $t\in N_i$ by centralizing an involution of $U$. Since $t$ centralizes $L_j$, its image centralizes the inner group and hence is trivial. This contradicts $t\in C_i\cap C_j$, proving (1).

## 6. A canonical lift before centrality of the odd core

For the [canonical-lift version](../lifting/Universal.md), suppose $K_i$ are the conjugates of a perfect group $K$ with $I=O(K)$ and $K/I$ quasisimple of even simple quotient order. Replace $L_i$ throughout by $K_i$ and take the corresponding centralizers and normalizers with the same rank and odd-intersection conditions. Suppose $K$ has a noncentral involution. We do not require $I\le Z(K)$.

If no four in $C_i$ normalizes a different $K_j$, then either all assertions of case 2 hold for the $K_i$, or
$$
     Z(K)[2]=1,\quad
     \text{there are commuting attached involutions across points},      \tag{5}
$$
and for **every** such pair $t\in D_i,u\in D_j$, the involution $u$ acts trivially on $K_i/I_i$ and $t$ acts trivially on $K_j/I_j$. The three involutions $t,u,tu$ are mutually conjugate and have distinct attachments. Every attached involution participates in some such pair.

Indeed the fixed-coset proof of §2 is unchanged. If $Z(K)[2]=1$ and $u$ acts nontrivially on $K_i/I_i$, its displacement on this quasisimple group is also nontrivial modulo its center. The image of $O(K_i\langle u\rangle)\cap K_i$ in $K_i/I_i$ is trivial. The isolated-involution argument therefore gives distinct commuting $u,u^h$ for $h\in K_i$, already impossible as in §2. More generally, any involution $b\in D_i$ participating in no commuting pair across points leads to a contradiction if one crossing exists. Choose any involution $y$ that does participate. This property is conjugacy invariant, so $by$ has even order. For the involution power $w$, the element $bw$ is attached and commutes with $b$. Hence $bw\in C_i$, so $w\in C_i$ and $y$ fixes $i$. A conjugate of $b$ is available at every point, forcing $y$ into the kernel of the action, impossible.

If instead $V_i=Z(K_i)[2]\ne1$, then the argument in §2 through the transvection conclusion uses only the actual center and the attachment property. In particular every attached involution is in the actual center of its component and $V_i$ has order four. Its image in $K_i/I_i$ is faithful, so the transvection induced by $u$ remains nontrivial there. By perfectness it is nontrivial modulo the center as well. In $K_i\langle u\rangle/\langle t\rangle$ the preimage of the odd core has intersection with $K_i$ mapping into $Z(K_i/I_i)$. Indeed after dividing $K_i/I_i$ by the image of $\langle t\rangle$ that intersection has odd image normal in a quasisimple group. Consequently the same isolated-involution and nonsquare argument in §2 works without change. This excludes crossings here. Finally §§3–4 use only the point data, a noncentral involution of $K_i$ and fusion control, so prove case 2 whenever there is no crossing.

In particular the quotient-action premise of [Cross §1](../lifting/Cross.md#1-setting-and-conclusions) is available in (5). For the selected lifts there, $K/I$ of rank at least two supplies an involution with noncentral image by [Noncentral](../../B5/Noncentral.md) under its catalogue hypothesis, and an involutory lift exists by a Sylow lift through the odd kernel. This use of Cross requires its further local hypotheses as stated there. Section 5 above requires actual quasisimplicity or a separate projection argument.

## 7. Dependencies and finite scope

The standardness conditions are those in [FullStandardCore](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Foundations/FullStandardCore.lean), blob 865dbd6f82b524a83c0985d7b623f0f2a3694556. The movement step is the odd-core form of III.1, with no use of ambient recognition. All orbit and subgroup choices in a table of size $n$ use at most $2^n$ masks. Conjugate point lists have at most $n$ entries. Dihedral powers are bounded by $n$ and the incidence count uses only pairs of points and involutions. The arithmetic conventions of [I.1](../../OddOrder/01-arithmetic.tex) therefore apply.
