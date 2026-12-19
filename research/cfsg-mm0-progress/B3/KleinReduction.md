
# B3.10 · A local reduction for Sylow order four

Assume B1, odd-order solvability. In this note $G$ has Sylow 2-subgroup $P=\langle t,u\rangle$ of order four, elementary abelian, and is nonabelian simple. We retain the notation $H=C_G(t)$, $U=O(H)$, $B=C_U(u)$, $I=\{x\in U:x^u=x^{-1}\}$, $m=|I|$, $r=[G:H]$ of [B3.8](KleinFour.md). For a group $L$ write $F(L)$ for the product of its normal prime-power cores $O_\ell(L)$.

We show the following.

1. If a proper subgroup containing $H$ has just one class of involutions, $G\simeq A_5$. This includes the strongly embedded case.
2. Otherwise $H$ is maximal in $G$. For each odd prime $p$ with $[O_p(U),u]\ne1$ we have $p\nmid r$.
3. Unless [B3.7](TorusRecognition.md) and [B3.8](KleinFour.md) already give recognition, there are an odd prime $p$ and a maximal $M\ne H$ with $N_G(P)\le M$, $O(M)\le B$ and
\[
                  1\ne X=C_{O_p(U)}(u)<O_p(U),\qquad N_G(X)\le M .
\]
   The involutions of $M$ generate a normal perfect subgroup $D$ centralizing $O(M)$, with $D/Z(D)$ nonabelian simple of Sylow order four, and $Z(D)=D\cap O(M)$ odd. In a minimal counterexample $D/Z(D)$ is therefore an odd $\operatorname{PSL}_2(q_0)$ or $A_5$.

Compare the [source centralizer structure](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/GorensteinWalter/Section2/Theorem26.lean) and [the source two cases](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/GorensteinWalter/Section2/Theorem210.lean). We use [B3.9](OddFusion.md) for odd-prime fusion. The proof of maximality is by induction independent of recognition of smaller simple groups.

## 1. A small-index argument

In any group of Sylow type $P$ with one involution class, the calculation of B3.8 §§1–4 for the principal column $q_1$ gives
\[
              8m^2/r=1+\sum_{i=1}^3 1/d_i,\qquad
              1+\sum_{i=1}^3 d_i=0,
\]
where $d_i$ are the three signed degrees besides the principal one. Indeed the principal $U$-character has fixed label $1_B$ and the four rows meeting it have involution value equal to the corresponding sign. These identities do not require $m>1$ or simplicity.

For simple $G$ each $d_i$ is 1 modulo four and $|d_i|\ge3$. With at most one negative signed degree, $8m^2/r\ge2/3$. There cannot be three negative degrees by the degree sum. With two negative degrees $-a,-b$ we have
\[
          8m^2/r=1-1/a-1/b+1/(a+b-1)\ge8/15 ,
\]
because the expression is increasing in each argument for integers $a,b\ge3$ and has that value at $a=b=3$.

If $H\le L<G$ and $L$ has one involution class, its involution centralizer $H$ and parameter $m$ are unchanged. Thus $8m^2/[L:H]\le4$ implies $[G:L]\le 15/2$. Moreover $L$ is strongly embedded. If an involution lies in $L\cap L^g$, conjugating within the two groups to align that involution with $t$ adjusts $g$ on both sides by members of $L$ to centralize $t$, so $g\in L$. Consequently $P$ acts freely on the nonbase cosets of $L$ and $[G:L]\equiv1\bmod4$. The index is five. By simplicity and perfectness the action embeds $G$ in $A_5$. Its order divides 60 and has 2-part four. Orders $4,12,20$ are impossible for a nonabelian simple group, by the Sylow count for order 20 and the action on the at most four Sylow 3-subgroups for order 12. Hence $G=A_5$.

Conversely if a strongly embedded subgroup exists, put a Sylow subgroup $P$ inside it. This is possible since the normalizer of any nontrivial 2-subgroup of a strongly embedded subgroup lies inside it, and the 2-group normalizer condition then makes its Sylow subgroup Sylow in $G$. It contains $H$ and $N_G(P)$, hence has just one involution class. The preceding argument applies. Also $m=1$ gives $H=C_G(P)\le N_G(P)<G$ and is covered.

We may now assume $m>1$ and that **every proper overgroup of $H$** has a normal odd complement. Indeed fusion inside a four-group is controlled by its normalizer, whose induced odd action is trivial or cyclic of order three. A trivial action gives the normal complement by transfer, and the other action gives one involution class. By B1 these overgroups are solvable.

## 2. Elementary normal-core facts

For a solvable finite group $L$, $C_L(F(L))\le F(L)$. Here and below $F(L)$ is nilpotent since its distinct normal prime cores commute, and it contains every normal nilpotent subgroup by taking the characteristic Sylow subgroups of the latter. For the centralizer assertion, its centralizer $C$ is normal in $L$ and $F(C)$ is central in $C$ because $F(C)\le F(L)$. If $C/F(C)$ were nontrivial solvable, lifting its last nontrivial derived group would give a characteristic nilpotent subgroup of $C$ larger than $F(C)$, impossible. The same argument shows that for any $L$ with $C_L(F(L))\not\le F(L)$ that centralizer is nonsolvable.

We will often use the following elementary coprime observation. If a $p'$-element $a$ centralizes a $p$-group $V$ acting on a $p$-group $R$, and the action of $a$ on $R$ fixes $C_R(V)$ pointwise, then $a$ fixes $R$. To see this, the sequence $R_0=R$, $R_{i+1}=[R_i,V]$ reaches 1 by nilpotence of $R\rtimes V$. If $a$ fixes $R_{i+1}$, then $[x^a,v]=[x,v]$ for $x\in R_i$, $v\in V$. Hence $x^a x^{-1}\in C_R(V)$ is fixed by $a$, so iteration through its order gives $x^a=x$. This is the needed case of the [Thompson lemma in the source](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/GorensteinWalter/Section2/Bender1970API.lean).

For a group $L$ whose Sylow order divides four and whose Sylow subgroup is elementary abelian, write $\bar L=L/O(L)$. If $L$ is nonsolvable then $\bar L$ has a normal nonabelian simple subgroup $E$ containing a Sylow 2-subgroup and with odd quotient. Indeed $O(\bar L)=1$. Take a minimal nontrivial normal subgroup $D$ there. It has even order. If it contains an abelian characteristic subgroup other than 1 it is elementary abelian of order two or four. A central involution would give a quotient with Sylow order at most two, hence solvable by transfer and B1. A normal four-group has centralizer with central Sylow subgroup, again solvable, and the action quotient embeds in $S_3$. Both are impossible. Otherwise take a minimal nontrivial normal subgroup $J$ of $D$. It has even order since $O(D)=1$. Its 2-part cannot be two, since a normal odd complement by transfer would be characteristic in $J$, contained in $O(D)$, forcing $J$ central of order two. Therefore $J$ contains a Sylow subgroup of $\bar L$. All $\bar L$-conjugates of $J$ are normal in $D$, and each contains every Sylow 2-subgroup of $D$. They intersect nontrivially, so minimality makes them equal and $J=D$. This proves the assertion. In particular all involutions of $L$ are conjugate, by conjugacy in the simple group of Sylow order four and lifting through the odd kernel by Sylow conjugacy. Here the simple-group fusion assertion is B3.3 §1.

If $C_L(F(L))\not\le F(L)$ then this nonsolvable normal subgroup has 2-part four by the same reasoning, so contains all involutions. These involutions centralize $O(L)$. Indeed each centralizes $F(O(L))$, so acts trivially on $O(L)/C_{O(L)}(F(O(L)))$ by preservation of the conjugation action. The latter centralizer lies in $F(O(L))$ by solvability. The discrepancy for each element is thus an odd-order element fixed by the involution, and is trivial by squaring. It follows that the normal subgroup generated by all involutions centralizes $O(L)$ and maps onto $E$. Its kernel is central, and its whole centre lies in the kernel since $E$ is centreless. It is perfect since its abelianization is generated by involutions and is also a quotient of that odd kernel.

## 3. Comparing maximal subgroups

Here is the part of the [maximal-subgroup comparison](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/GorensteinWalter/Section2/Lemma23ControlCore.lean) needed below. Let $A,M$ be maximal subgroups of simple $G$ and assume $F(A)$ is self-centralizing in $A$. Suppose $M$ contains a subgroup $S\le F(A)$ self-centralizing in $F(A)$. This holds in particular for $S=N_{F(A)}(X)$ if $1\ne X\le F(A)$ and $N_G(X)\le M$, since $X\le S$. Write $\pi_A$ for the primes of $F(A)$ and $S_p$ for the Sylow $p$-subgroup of $S$. Each $S_p$ contains $Z(O_p(A))$ and $C_{O_p(A)}(S_p)\le S_p$.

For $Y=O_p(M)$, $Y\cap A$ centralizes each $S_\ell$ with $\ell\ne p$. Indeed $S_\ell$ normalizes $Y$ and $O_\ell(A)$ is normal in $A$, so the commutator lies in $Y\cap O_\ell(A)=1$. By the coprime observation of §2 applied to $O_\ell(A)$ this extends to
\[
                 [Y\cap A,O_\ell(A)]=1\qquad(\ell\ne p).      \tag{1}
\]
Thus $Y\cap A=1$ if $p\notin\pi_A$. If $p\in\pi_A$ then $C_Y(S_p)\le A$ since it centralizes $Z(O_p(A))$, whose normalizer is $A$ by simplicity and maximality. For any $\ell\ne p$ now apply the same coprime observation to $Y$ with $S_p$ acting and the commuting group $S_\ell$ fixing $C_Y(S_p)$ by (1). Hence $S_\ell$ centralizes $Y$. If $|\pi_A|\ge2$, taking $\ell\in\pi_A\setminus\{p\}$ gives $Y\le A$ by the normalizer of $Z(O_\ell(A))$.

Suppose both Fitting subgroups are self-centralizing in their groups. When the containment of self-centralizing subgroups holds in both directions, (1) gives $\pi_A=\pi_M$ since the respective $S_p$ are nontrivial for every prime in the support. If this common set is a singleton with odd prime, B3.9 §6 gives $A=M$. If it contains at least two primes, we have $F(A)\le M$ and $F(M)\le A$ by the preceding paragraph. We give the equality argument explicitly.

Fix distinct primes $p,\ell$ in the common set, write $P_0=O_p(A)$, $Q_0=O_\ell(A)$ and let $X_0,Y_0$ be their respective normal closures in $M$. By (1), $X_0$ centralizes all the prime factors of $F(M)$ except possibly its $p$-part, and likewise $Y_0$ except possibly its $\ell$-part. Hence $[X_0,Y_0]$ centralizes $F(M)$ and lies in $Z(F(M))$. For $x\in X_0$, $y\in Q_0$, the $p$-part of $[x,y]$ is trivial. In fact in the expansion of $[x,y^{|y|}]$ as a product of conjugates of $[x,y]$, all those $p$-parts are equal since $Q_0$ centralizes $O_p(M)$. This proves $[[X_0,Q_0],P_0]=1$. Together with $[Q_0,P_0]=1$ the three-subgroup commutator identity gives $[[X_0,P_0],Q_0]=1$. Equivalently, conjugating $[x,v]$ with $x\in X_0,v\in P_0$ by $y\in Q_0$ replaces $x$ by $x[x,y]$, where $[x,y]$ centralizes both $P_0$ and $X_0$ by its prime factors. Thus $[X_0,P_0]\le C_G(Q_0)\le A$.

The normal closure of $P_0$ inside $X_0$ consequently lies in $A$, where $P_0$ is normal. This makes $P_0$ subnormal in $M$ by a chain of length at most three. A subnormal $p$-subgroup lies in the $p$-core by successively taking characteristic $p$-cores up the chain. Hence $O_p(A)\le O_p(M)$. Reversing the argument gives equality, and the normalizer of this nontrivial subgroup gives $A=M$.

In particular a single containment as above suffices when $A,M$ are conjugate and $\pi_A$ contains an odd prime. For at least two primes the first direction gives $F(M)\le A$, so the second applies with $F(M)$ itself. More generally this works if $\pi_M\subseteq\pi_A$ and $|\pi_A|\ge2$. The same arguments apply to all dihedral Sylow types when the stated Fitting and prime hypotheses hold.

## 4. Odd $p$-subgroups normalized by a centralizer

We prove maximality of $H$ for simple groups of Sylow type $P$ except $A_5$, by order induction. Assume the assertion at smaller simple sections, and that the small-index case of §1 has been excluded in $G$.

For every proper subgroup $L<G$, every involution $v\in L$ and every odd $p$-subgroup $Y\le L$ normalized by $C_L(v)$, we have
\[
                            [Y,v]\le O_p(L).                  \tag{2}
\]
First its image in $L/O(L)$ is trivial. In a solvable quotient with trivial odd core the Fitting subgroup is a self-centralizing 2-group. If it has order two it is central and equals the quotient by self-centralization. Otherwise a normal Sylow four-group contains the involutions. In either case $v$ maps to a normal 2-subgroup, giving the assertion. A trivial quotient and odd-order groups need no argument.

For nonsolvable $L$ use the simple group $E$ of §2. The image of $C_L(v)$ is the full quotient centralizer by adjustment through the odd kernel. Thus the intersection of the image of $Y$ with $E$ is normalized by $C_E(\bar v)$. If $E$ is different from $A_5$, maximality of this centralizer by induction implies that it contains the intersection. Indeed a nontrivial odd subgroup has proper normalizer in simple $E$. For $A_5$ no nontrivial odd $p$-group is normalized by a four-group. Its Sylow 3- and 5-subgroup normalizers have orders 6 and 10, by counting the ten subgroups of order three and six of order five in the permutation model. In every case the intersection centralizes $\bar v$. The image of $[Y,v]$ lies in this intersection, and a commutator $y^{-1}y^v$ is inverted by $v$, so has trivial image. This proves $[Y,v]\le O(L)$.

Put $Z=[Y,v]$. It is normalized by $C_L(v)$ and satisfies $[Z,v]=Z$, since it is generated by elements inverted by $v$ and these have odd order. To show $Z\le O_p(L)$ we may quotient out $O_p(L)$. The image of $Z$ retains both properties, by lifting the involution centralizer as above, and lies in the odd core of the quotient. We can thus assume $O_p(L)=1$. Let $R$ be any prime core of the solvable group $O(L)$, for prime $\ell\ne p$. Then $C_R(v)$ centralizes $Z$ by coprimality, since it normalizes $Z$ and $R$ is normal in $L$. For $z\in Z$ inverted by $v$, the action of $z$ on $R/\Phi(R)$ is semisimple over a splitting field in characteristic $\ell$. Any nontrivial eigenvalue is different from its inverse by odd order. Its eigenspace would be swapped with that of its inverse by $v$, giving a $v$-fixed vector moved by $z$. This is impossible since the fixed space comes from $C_R(v)$. Over the base field each invariant coset has a fixed representative by odd cardinality, and linear kernels extend by ordinary elimination. Thus $z$ acts trivially, and the generator-tuple argument of B3.9 §2 gives $[z,R]=1$. The inverted generators of $Z$ therefore centralize $F(O(L))$, so $Z\le F(O(L))$ by solvability, forcing $Z=1$. This proves (2).

A useful form of (2) is the following. If $Q$ is a $p$-subgroup normalized by $C_G(v)$, and $Q_0\le Q\cap L$ with $[Q_0,v]=Q_0$, apply (2) to $Q\cap L$ to get $Q_0\le O_p(L)$. Compare [the invariant closure step](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/GorensteinWalter/Section2/DGroupInvariantClosurePCommutator.lean).

## 5. Maximality of the involution centralizer

Suppose some maximal $A_0$ containing $H$ is larger than $H$. By §1 it is solvable with a normal odd complement. Its 2-core is trivial. Indeed any normal 2-subgroup lies in $P$ and centralizes the odd complement, while $u,tu$ act nontrivially on $U$ since $m>1$. If $t$ centralized that complement it would be central in $A_0$, impossible. The self-centralization of $F(A_0)$ now gives an odd prime $p$ such that $t$ acts nontrivially on $O_p(A_0)$.

Choose a smallest $H$-invariant $Q\le O_p(A_0)$ with $[Q,t]\ne1$. Then $[Q,t]=Q$ by the inverted-generator argument. Also $Q$ centralizes $O_p(H)$. Indeed $[Q,O_p(H)]$ is $H$-invariant and proper in $Q$ because the action on the Frattini quotient of $Q$ by the $p$-group $O_p(H)$ has nonzero coinvariants, by the fixed-vector argument on its dual. Thus $t$ centralizes $[Q,O_p(H)]$, by minimality, and it centralizes $O_p(H)$. It follows from $[x^t,y]=[x,y]$ that $x^t x^{-1}$ centralizes $y$ for $x\in Q,y\in O_p(H)$. These elements generate $Q$.

Choose a maximal $A$ containing $N_G(Q)$. It contains $H$, so is solvable, and $Q\le O_p(A)$ by (2). The involution $t$ acts by inversion on $Q/\Phi(Q)$. One of $u,tu$, call it $s$, has nonzero fixed space there since these two actions are negatives of one another. A fixed coset has a fixed representative since its order is odd. Hence
\[
                   X=[C_Q(s),t]\ne1,\qquad [X,t]=X .
\]
Choose $g\in N_G(P)$ taking $t$ to $s$. Since $X$ lies in $Q\cap H^g$ and $Q\cap A^g$, both groups on the right containing $t$, (2) gives
\[
                     X\le O_p(H^g)\cap O_p(A^g).
\]
In particular $Q^g$ centralizes $X$ by the preceding centralization statement.

Take a maximal $M$ containing $N_G(X)$. It contains $P$ and $Q^g$. Applying (2) first at $t$ using $Q$, then at $s$ using $Q^g$, gives $X,Q^g\le O_p(M)$. Its Fitting subgroup is self-centralizing, since otherwise by §2 $t$ centralizes $O(M)$ contrary to $[X,t]=X$. Now $M$ contains $N_G(X)$ with $X\le O_p(A^g)$, and $A^g$ contains $N_G(Q^g)$ with $Q^g\le O_p(M)$. Section 3 in both directions gives $M=A^g$. But $N_G(X)\le M$ with $X\le O_p(A)$ also gives $A=M$ by the conjugate case. Thus $g$ normalizes $A$, hence lies in $A$ by maximality and simplicity. This is impossible since a member of $A$ taking $t$ to $s$ would contradict the normal odd complement of $A$. This proves maximality. The argument implements the [odd prime core centralization](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/GorensteinWalter/Section2/OddQCoreCentralized.lean) for the Sylow four-group.

## 6. Normalizers of fixed subgroups

Suppose an odd prime $p$ has $A_p=O_p(U)$ with $[A_p,u]\ne1$. The group $H$ normalizes $A_p$, so $N_G(A_p)=H$. If $T$ is Sylow $p$ in $H$, it contains $A_p$. Its centralizer lies in $H$ and has just one involution, $t$. Indeed each other involution in $H$ is $U$-conjugate to $u$ or $tu$ and acts nontrivially on the normal $A_p$. Thus $N_G(T)\le H$, forcing $T$ Sylow in $G$ by the normalizer property. In particular
\[
                          p\nmid r.                           \tag{3}
\]

For any prime $p\mid m$, choose a Sylow $p$-subgroup $T$ of $U$ invariant under $u$, possible since the number of Sylow subgroups of the odd group $U$ is odd. It cannot be centralized by $u$, since otherwise $T\le B$ would give $p\nmid m$. We do **not** infer from this alone that $u$ moves $O_p(U)$. For the required conclusion we distinguish two cases.

If $u$ acts on every nontrivial $A_p$ either trivially or without nonidentity fixed points, then on each such subgroup it acts centrally in its automorphism group. In the second case it acts by inversion on an abelian group. Each $x\in I$ therefore acts on these subgroups identically to its inverse since $x^u=x^{-1}$. Its odd order forces it to centralize $F(U)$, so $x\in F(U)$. Consequently $I$ is the product of the inverted prime cores, an abelian subgroup. Its prime divisors all satisfy (3), hence $\gcd(m,r)=1$. B3.8 gives $B\le U'$. Since $U=IB$ and $I\cap B=1$, the quotient gives $B=B'$, hence $B=1$ by B1.

For every nonidentity $x\in I$ we have $H\le N_G(\langle x\rangle)$, because $B=1$, $I$ is abelian, $t$ centralizes it and $u$ inverts it. Since $H$ is maximal and $G$ simple, $N_G(\langle x\rangle)=H$. Thus $C_G(x)\le H$. Now B3.8 gives recognition.

It remains to treat the existence of an odd $p$ with
\[
                 1\ne X=C_{A_p}(u)<A_p .                      \tag{4}
\]
Here (3) holds for this $p$. Put $U_u=O(C_G(u))$. The subgroup $X\le B$ is normal in $B$ and lies in $U_u$, since $B$ is the odd subgroup of $C_G(P)$. Take a $t$-invariant Sylow $p$-subgroup $R$ of $U_u$ containing $X$.

Start with a $t$-invariant $p$-subgroup containing $X$ of largest order. If it is smaller than a Sylow subgroup, its normalizer in $U_u$ has a quotient by it of order divisible by $p$. This quotient is odd, so $t$ stabilizes a Sylow $p$-subgroup there by the odd number of choices. Lifting gives a larger invariant $p$-subgroup, impossible.

The group $R$ cannot lie in $H$. Otherwise it is a Sylow $p$-subgroup of $U$ by equal orders and contains $A_p$, so $u$ would centralize $A_p$. Also $[N_R(X),t]\ne1$. If $t$ centralized $N_R(X)$ it would centralize $X$ and $C_R(X)$ and hence all of $R$ by the coprime observation of §2. Thus $N_G(X)$ is contained in a maximal $M\ne H$ with $P,B\le M$, and
\[
          1\ne[N_R(X),t]\le R\cap [M,t].                      \tag{5}
\]

Suppose $F(M)$ is self-centralizing. We have $F(H)=F(U)\times\langle t\rangle$, since $O_2(H)=\langle t\rangle$ by $m>1$. Apply §3 in the direction $H$ to $M$ using $X$. For primes in $\pi_H$, their cores in $M$ lie in $H$. For primes outside $\pi_H$, their cores in $M$ meet $H$ trivially and $t$ acts on each of them by inversion, since $H=C_G(t)$ and each is odd. Thus $t$ acts centrally in $\operatorname{Aut}(F(M))$. Hence $[M,t]\le C_M(F(M))\le F(M)$. The nontrivial $p$-subgroup $[N_R(X),t]$ in (5) consequently lies in $O_p(M)\le H$. This is impossible since it is generated by odd elements inverted by $t$.

We have shown that $F(M)$ is not self-centralizing. Section 2 now gives precisely the asserted perfect subgroup $D$ and $O(M)\le B$, since $P\le D$ centralizes $O(M)$. Also $N_G(P)\le M$ because $C_G(P)=PB\le M$ and fusion in $M$ gives the whole cyclic action of order three.

## 7. What remains and arithmetic cost

The surviving local obstruction is (4) with the subgroup $M$ of §6. For the prime involved we know that $p\nmid r$, and a Sylow $p$-subgroup of $H$ is Sylow in $G$. If there is no such prime we have recognition by §6. The inference $\gcd(m,r)=1$ for *every* $G$ would require further information about primes of $m$ outside the support of $F(U)$. We have used it only in the uniform fixed-point case.

The proof uses B1 on odd sections, the finite-character calculations of B3.8, the normalizer comparison of B3.9, and subgroup and quotient lists as in v2 §§2, 4 and 6. The maximality induction concerns simple sections of one fixed root table. The eigenvalue calculation in §4 can use a splitting field for the characteristic polynomial of one cyclic operator, adjoining one factor root at a time by degree-bounded trial division. The number of adjunctions is at most the dimension and each multiplies the field degree by at most that dimension. Fixed-vector, derived-series, normal-closure and subgroup searches have finite table bounds. Thus the added induction predicates can be evaluated by primitive recursive traces.
