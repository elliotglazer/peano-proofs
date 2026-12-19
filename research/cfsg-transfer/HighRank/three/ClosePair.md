# The comparison of two elementary groups at different labels

Work in the strong elementary quotient setting of [Derived](Derived.md), without any class bound. Write
$$
                   Y=UPT_1,\qquad Y/U=P\rtimes\Sigma.
$$
In particular $P$ is a 3-group of elementary rank three, and the elementary 2-group $\Sigma$ acts faithfully on $P$. Let $Z=\Omega_1 Z(T)$, $A=\Omega_1 Z(U)$ and suppose
$$
                            [Z,P]=1.                                 \tag{1}
$$
Thus $Z$ is central in $Y$. In fact $P$ fixes $A$, since a nonzero $[A,P]$ would have a nonzero $T$-fixed vector in $Z$ by the fixed-vector argument, contrary to coprime decomposition. Every nonzero member of $A$ has its centralizer contained in $H$, by local containment.

The conclusion below applies to a natural escaping group of **any** of the possible field sizes including two. It does not have the large-displacement premises of [Bridge](Bridge.md).

## 1. Displacements with trivial stabilizers

Let $V$ be a binary $P\rtimes\Sigma$-module, and call a nonzero vector free when its stabilizer in $P$ is trivial. Take $S\le\Sigma$ and a subspace $V_0$ such that
$$
             L=[V_0,S]\quad\text{has only free nonzero vectors}.
$$
Here $[V_0,S]$ is the span of all differences, even if $V_0$ is not invariant. We will use the following facts.

1. If $s\in S$ with $[V_0,s]\ne0$, then
   $$
               d_V(s)\ge 3,\qquad
               d_V(s)\ge\dim[V_0,s]+2.                               \tag{2}
   $$
2. If $[V,S,S]=0$ and $L\ne0$, then $r_2(S)=1$.
3. If $\dim L=1$ and $\operatorname{codim} V_0\le2$, then also $r_2(S)=1$.

Take an $S$-invariant elementary triple $D\le P$ containing the order-three layer of an invariant self-centralizing abelian normal subgroup by [Code, §1](Code.md). The action of $S$ on $D$ is faithful by [Elementary, §1](Elementary.md). Extend scalars to the field of four elements and decompose for the action of $D$. Opposite individual nonzero weights give binary summands, called pairs. The support of each free vector spans the full ternary dual of $D$, since a nonidentity member of the common kernel of its weights would fix the vector.

For (2), decompose into orbits of $s$ on the pairs and retain the fixed summand of $D$ separately. A pair preserved by $s$ costs at least one dimension of displacement if the projection of $[V_0,s]$ on that pair is nonzero. Two pairs interchanged by $s$ cost at least two dimensions, since each pair has binary dimension at least two. This proves the first inequality by the support of a nonzero vector. Further, one can discard a union of orbits involving at most two pairs and costing at least two dimensions of displacement. If a two-pair orbit occurs, use it. Otherwise discard two of the contributing single pairs. The projection of $[V_0,s]$ away from these orbits is injective by the support condition. It lands in the remaining displacement space, proving the second inequality.

For the second assertion take $s\in S$ and $v\in V_0$ with $v^s+v=w\ne0$. Consider any individual weight $\lambda$ in the support of $w$ which is not invariant under $S$. Under
$$
                              [V,S,S]=0                               \tag{3}
$$
its orbit has size two. In fact two independent exchanges by $a,b$ would make $(a-1)(b-1)$ nonzero on its individual space, by the four distinct weight components. Moreover $S_\lambda$ acts trivially on this space, since a nonzero displacement there would be moved by an operator exchanging the two spaces. Consequently $s\notin S_\lambda$.

This alone does not say that $S_\lambda$ is the same subgroup for all these weights. Use the fact that every nonzero $v^t+v$ for $t\in S$ is free. Choose a simultaneous sign basis of $D$. Each weight moved by $S$ has its nonzero coordinates amongst the fixed axes and axes of a **single** nontrivial sign, since the orbit has size two. Thus the projection of the support of $v^t+v$ onto any axis of nontrivial sign can be nonempty only if $t$ is negative on that sign. Every nonzero $v^t+v$ has spanning support, so $t$ must be negative on every occurring nontrivial sign of $D$. There is at most one such $t$ by faithfulness on $D$. The complement of a proper stabilizer in $S$ therefore has size one, proving the second assertion.

For the third, take $s$ with $[V_0,s]\ne0$. By (2), $d_V(s)\ge3$, while $\dim L=1$ and $\operatorname{codim} V_0\le2$ give the opposite bound. Equality implies $C_V(s)\le V_0$ and hence $[V,s]\le V_0$. Thus $[V,s,S]\le L$. Each product $(s-1)(t-1)$ is zero. On the binary fixed part of $D$ or on an orbit of at most two pairs this follows by the support test. For an orbit of four distinct pairs under $\langle s,t\rangle$ the product would have rank at least two, since its projection from a pair back onto itself is the identity. This is impossible by $\dim L=1$. We have proved $[V,s,S]=0$. For any $t$ acting trivially on $V_0$, $[V,t]$ is centralized by $s$ and thus lies in $V_0$. The same is true if $t$ moves $V_0$, by the equality argument just given with $t$ in place of $s$. It follows that $[V,S]\le V_0$ and $[V,S,S]\le L$. The very same product test for any two members of $S$ proves (3). Apply the second assertion.

## 2. A reciprocal comparison with no equality of ranks assumed

Use two conjugate copies indexed by $i,j$ of the above data. Suppose $H_i\ne H_j$. Suppose elementary groups $W_i,W_j$ have the properties below at each of their own labels, writing the conditions at $i$ explicitly.
$$
 \begin{gathered}
  Z_i\le W_i\le U_i,\qquad W_i\triangleleft Y_i,\qquad
  [W_i,U_i]\le Z_i,\qquad C_{P_i}(W_i)=1,\qquad W_i\le T_j .
 \end{gathered}                                                       \tag{4}
$$
Then
$$
                    W_j\le U_i,\quad W_i\le U_j,\quad
                            [W_i,W_j]=1 .                             \tag{5}
$$

Indeed put
$$
 S_i=\pi_i(W_j)\le\Sigma,\quad k_i=r_2(S_i),\quad
 V_i=W_i/Z_i,\quad V_{0i}=(W_i\cap U_j)Z_i/Z_i .
$$
Here $\pi_i:T_i\to T_i/U_i$ is the transported map, so $\operatorname{codim} V_{0i}\le k_j$. The action on $V_i$ is through $P_i\rtimes\Sigma$, faithful on $P_i$ since it fixes $Z_i$ and the kernel fixing both layers acts by shears of 2-power order. The groups $W_i,W_j$ normalize each other by (4). Their commutator lies in both elementary groups, so
$$
                    [V_i,S_i,S_i]=0,\qquad
          [V_{0i},S_i]\le (W_i\cap Z_j)Z_i/Z_i .
$$
Every nonzero vector on the right is free for $P_i$. In fact $Z_i\cap Z_j=1$ by control and strong embedding, and $C_G(a)\le H_j$ for $1\ne a\in Z_j$. If a member of $P_i$ fixes the image of $a$ modulo $Z_i$, it fixes $a$ itself by odd order since it centralizes $Z_i$, hence is trivial by strong embedding.

By the weight-orbit estimate of [Strict, §2](Strict.md) on the dual module,
$$
                                d_{V_i}(S_i)\ge k_i .
$$
If $[V_{0i},S_i]=0$ this gives $k_i\le k_j$. Otherwise §1 gives $k_i=1$ and $k_j\ge2$ by (2) since the rank loss from restriction is at most the codimension. Thus $k_i\le k_j$ always and strictly in the latter case. Reversing the labels gives equality and $[V_{0i},S_i]=0$ at both labels.

Suppose $k_i=k_j>0$. We have equality $d_{V_i}(S_i)=k_i$. Thus $S_i$ has a basis of transvections on $V_i$. To recall the equality argument, take the invariant order-three layer used in §1 and decompose the individual weights under $S_i$. An orbit of length $2^b$ costs at least $2^b-1$ dimensions in fixed codimension, since a fixed vector there is determined by one component. The sum of the orbit ranks $b$ is at least $k_i$ by faithfulness. Equality forces all nontrivial orbits to have length two, multiplicity one and independent signs, with no additional displacement, including on the trivial weight space. Hence an element moving one of these orbits and fixing the rest acts as a transvection. Its displacement is supported on at most two individual weights. Alternatively the transvection calculation of [KernelLine, §3](KernelLine.md) gives an orbit of three nonzero vectors under $P_i$ for its displacement line, since it acts nontrivially on $P_i$. In either description a plane of $P_i$ fixes that vector. In the weight description use that binary descent forces the two individual nontrivial spaces exchanged by this generator to be opposite. In the orbit description the kernel in $P_i$ has index three and meets an elementary triple in a plane.

Lift the transvection basis of $S_i$ into $W_j$, and similarly lift the other basis into $W_i$. Adjoin generators of $W_j\cap U_i$ and $W_i\cap U_j$ to the respective lists. For any pair of generators from the two lists, their commutator lies in $W_i$ and has image either zero or one of the transvection displacements in $V_i$. Its lift is fixed by a plane of $P_i$ by (1) and oddness. The same statement at $j$ fixes the *same commutator* by a plane of $P_j$. If nontrivial its centralizer lies in both $H_i$ and $H_j$ by local containment and contains a three, impossible by strong embedding. Thus the two lists commute. This contradicts $k_i>0$ by the lower bound on displacement. Both ranks are therefore zero. Now $[W_i,W_j]\le Z_i\cap Z_j=1$, proving (5).

## 3. A return from a pair of closest vertices

Suppose $X$ over $T$ has the natural action of [Gap](Gap.md). Use (1) and put
$$
     R=O_2(X),\quad E=\langle Z^X\rangle,\quad M=X\cap H=N_X(T),
     \qquad Q=O_2(H).
$$
The other hypotheses of [Primitive, §4](Primitive.md) and strong 3-embedding are in force. Thus $X/R=\operatorname{SL}_2(q)$, $q=2^n$, $n$ odd, $E$ natural, $|Z|=q$ and $R=C_T(E)$. We have $E\le U$ by [CrossingAll](CrossingAll.md). The image of $U$ on the translations is invariant under $M$ since $U=T\cap K$. If zero, then $E\le A$ contrary to $3\nmid |C_G(E)|$. Thus $T=RU$. Also $E\le Q$ by the argument in [Bridge, §3](Bridge.md), which only uses $Z\le Q$, the natural action including the torus, and [Binary](Binary.md) at this step. In particular $3\nmid|C_H(v)|$ for $v\in E\setminus Z$, by control and strong embedding at the other line labels.

Write $W=\langle E^P\rangle$. Suppose $W$ abelian. Then
$$
 W\text{ elementary},\quad W\triangleleft Y,\quad
         Z\le W\le Q,\quad [W,U]\le Z,\quad C_P(W)=1.
$$
Indeed $W$ is generated by elementary groups and $T_1$ normalizes both $E$ and $P$. It is normalized by $U$ since all these generators are, and the commutator assertion follows from $[E,U]=Z$ and (1). Finally $C_P(E)=1$ suffices for faithfulness. We have $C_T(W)\le R\cap U$, by the centralizer of $E$ and the faithful induced action of $\Sigma$ on $P$ represented faithfully on $W/Z$.

Use the graph in [Return, §1](Return.md) with vertex stabilizers $X,Y$ and edge stabilizer $T$. Its proof through transport of a closest noncommuting pair applies. In detail the vertices of the second type carry conjugate groups $W_i$ independent of representative. If they all commute their join is a nontrivial normal 2-subgroup of $\langle X,Y\rangle$, normalized by $P$ and $X$, impossible by local containment. At a closest noncommuting pair one can carry the first group along a shortest path to the last edge. At an intermediate vertex of the second type it centralizes the group there, hence lies in the local $U$ by the displayed centralizer condition, so it passes to the next edge. At an intermediate vertex of the first type it centralizes the transported $E$, since $E$ is in the previous group of the second type. It therefore lies in the local $R$ and passes to the next edge. Reverse the path to transport the other group. Thus the two groups have the mutual edge containment of (4).

By §2 their $H$-labels agree. Since $N_G(H)=H$, conjugating two noncommuting generators back yields $h\in H$ with
$$
                         [E,E^h]\ne1 .                               \tag{6}
$$
Here a generator means one entire subgroup $E^p$. Both subgroups in (6) lie in $Q$ so lie in both Sylow kernels $U,U^h$. Each natural action gives the whole displacement line as soon as it is nontrivial, and consequently
$$
                   [E,E^h]=Z=Z^h,\qquad E^hR=T.                      \tag{7}
$$
For the last conclusion $C_{E^h}(E)=Z^h$ by the natural action at the second subgroup, so $|E^hR:R|=q$. In particular $K=U$ and $W$ abelian are incompatible if $Z$ is central in $H$ and $H=Y$: all $H$-conjugates of $E$ then lie in $W$.

### Scope

The same return holds if the larger $W^+=\langle E^{N_H(U)\cap N_H(Z)}\rangle$ is abelian, by applying the proof to $W\le W^+$. This argument only addresses the natural action under (1). It supplies no assertion that $W$ or $W^+$ is abelian. The condition $[V,S,S]=0$ in §1 is essential to the proof with higher-dimensional $L$. In §2 it follows from mutual normalization and abelianness, independently of the codimensions.

## 4. At three labels a noncommuting pair is necessary already in the normalizer

Assume $q=2$ in §3. Then
$$
                              W^+\text{ is nonabelian}.              \tag{8}
$$
Suppose it abelian. Transport the groups at the three point labels of $X/R=S_3$ as in [Intersection, §§1–2](Intersection.md) using $W_i$ for the transports of $W^+$, which is now elementary, contained in $Q$, normalized by $Y$ and satisfies $[W^+,U]\le Z$. Since $M=T$ normalizes all the data, the transports are unambiguous. Each $W_i$ centralizes $E$ and thus lies in $R$. We have (4) for each pair with $H_i\ne H_j$, hence (5). In particular their join is an elementary group normal in $X$.

Put $W_*=\bigcap_i W_i$ and $R_i=R\cap U_i$. By (6)–(7) and the same two steps as in Intersection, §2,
$$
                    W_j\cap Q_i=W_*\qquad(j\ne i).
$$
Indeed the element above the transposition at $i$ in $E^{h_i}$ moves a member of $W_j\cap Q_i$ only by a factor in $Z_i\le E$, so that member lies in the third label's $W_k$. Now it lies in $W_k\cap Q_j$ so applying this once more puts it also in $W_i$.

By [Subspace](Subspace.md),
$$
                  c=\log_2|W_i:W_*|\le2.                            \tag{9}
$$
Use $K_i/Q_i$ on $Q_i/\Phi(Q_i)$, with the image of $W_j$ as acting subgroup. The hypotheses on this action and its quadratic condition follow exactly as in Intersection, §3, since $W_j\le U_i$ and the join is elementary and normalized by $Q_i\le X$. The image of $Q_i\cap U_j$ has codimension at most $1+s$ by $|U_i:R_i|=2$, $|R:R_j|=2^s$ with $s=r_2(\Sigma)\le3$. Its total displacement under $W_j$ has dimension at most one by $[U_j,W_j]\le Z_j$. Hence $2c\le2+s\le5$, proving (9).

For $i\ne j$ apply §1 at $j$ to
$$
 V=W_j/Z_j,\qquad V_0=W_*/Z_j,\qquad S=\pi_j(R_i).
$$
The action of $P_j$ on $V$ is faithful by the argument at (4). We have $[V_0,S]\le E/Z_j$, since $[W_*,R_i]\le Z_i$. The nonzero vector in $E/Z_j$ is free, again by the centralizer of the other line. Hence whenever $R_i$ acts nontrivially on $W_*$, the third assertion in §1 and (9) give $r_2(S)=1$. Note that $R_i\cap U_j$ centralizes $W_*$ since its displacement lies in $Z_i\cap Z_j$. Thus in all cases
$$
                        d_{W_*}(R_i)\le1 ,                           \tag{10}
$$
using the single image line $Z_i$ and the fact that the action factors through a group of rank at most one in the nontrivial case.

But
$$
                        C_{W_*}(R_i)\cap C_{W_*}(R_j)=E.             \tag{11}
$$
The inclusion from right to left uses $E\le Z(R)$. For the reverse let $w$ centralize the two subgroups. Choose $u_i\in U_i\setminus R_i$ and $u_j\in U_j\setminus R_j$. The commutators of $w$ with them belong respectively to $Z_i,Z_j$. The map
$$
              E\longrightarrow Z_i\times Z_j,\qquad
                      a\longmapsto([a,u_i],[a,u_j])
$$
is a linear isomorphism by the two distinct fixed lines. Thus $w$ can be adjusted by a member of $E$ to centralize both $U_i$ and $U_j$. It now belongs to $A_i\cap A_j=1$, by control of $A$ under (1) and strong embedding. This proves (11).

By (10)–(11), $\dim W_*\le4$. On the other hand $W_j/Z_j$ has dimension at least six by its faithful action of an elementary triple, so $\dim W_*\ge5$ by (9). This contradiction proves (8).

In particular (8) applies whenever $X$ gives the natural action at two and $C_A(P)\ne1$ and all nonzero members of $Z$ are controlled. Indeed $|Z|=2$ and $C_A(P)$ is invariant under $T$ so (1) holds automatically. Since $N_H(U)$ normalizes $A$ but need not normalize $Z$, the intersection in the definition of $W^+$ has been retained.

## 5. The noncommuting pair at three labels

We now exclude (8). Consequently there is **no natural action at two with $Z$ fixed by $P$** in the present setting.

Suppose $q=2$. By (8) choose $h\in N_H(U)\cap N_H(Z)$ with $[E,E^h]\ne1$ by conjugating back a noncommuting pair of generators of $W^+$. Thus $E^h\le U$ and $[U,E^h]\le Z$. A member $b_i\in E^h$ moving $E$ at the original label $i$ has the properties
$$
 b_i^2=1,\qquad b_i\in U_i\setminus R_i,\qquad [U_i,b_i]\le Z_i,
   \qquad U_i=R_i\langle b_i\rangle,\quad R_i=U_i\cap R.             \tag{12}
$$
Transport such an element to each label independently. These choices need not form a conjugation-invariant list. Use
$$
                       J=\bigcap_i R_i .
$$
This is normal in $X$, and $E\le J$. We have $[J,b_i]\le Z_i$. Fix any two labels $i,j$. As in (11) the map from $E$ to $Z_i\times Z_j$ given by commutation with $b_i,b_j$ is a linear isomorphism. Since $E\le Z(R)$, we obtain an actual direct product
$$
                  J=E\times C_J(\langle b_i,b_j\rangle),\qquad
                          \Phi(J)\cap E=1 .                           \tag{13}
$$
In detail, multiply any given member of $J$ by the unique element of $E$ making both commutators trivial. This requires neither commutation of $b_i,b_j$ nor abelianness of $J$.

For $r\in R$ let $\pi_i(r)$ be the image in $\Sigma$ at label $i$. The coordinate map
$$
                         R/J\longrightarrow \Sigma^3
$$
is injective and equivariant for the three-letter permutation action of $X/R$. Indeed each coordinate is invariant under the point stabilizer $T_i$, since the quotient $\Sigma$ is abelian. Write $L$ for the image. We give the needed description directly. For $(a,b,c)\in L$ the sum of it and its two cyclic translates is the diagonal $(d,d,d)$ with $d=a+b+c$. Thus $L$ is the direct sum of its diagonal part and its zero-sum part. The zero-sum part consists of
$$
                (a,b,a+b)\qquad (a,b\in F)
$$
for a subspace $F\le\Sigma$. In fact permuting a zero-sum triple by one transposition and adding gives two equal entries and one zero. The values occurring as equal entries form the same subspace $F$ at all positions. Each original entry occurs this way, and conversely such triples generate the displayed subspace.

By (12) the image of $R_i/J$ is fixed by the transposition $b_iR$. Its $i$th coordinate is zero, so its other two coordinates are equal. Hence $R_i/J$ is exactly the subspace of triples with zero at $i$ and a common $a\in F$ elsewhere. In particular
$$
                  R_i\le [R,B]J,\qquad B=\langle b_i^X\rangle.
                                                                         \tag{14}
$$
Indeed the normal subgroup $B$ maps onto $S_3$, and the zero-sum triples just specified are differences of two zero-sum triples permuted by transpositions.

The group $B$ centralizes $J/E$, since $J,E$ are normal in $X$ and $b_i$ centralizes $J/E$. Thus $[R,B]$ centralizes it as well. Suppose $\Phi(J)\ne1$. Take a nonzero member of $\Phi(J)\cap\Omega_1 Z(J)$ by normality in the 2-group. It is fixed by $B$ and $[R,B]$ since they fix it modulo $E$, preserve $\Phi(J)$, and (13) holds. By (12)–(14) it is fixed by every $U_i$. Here every chosen $b_j$ also acts trivially on $J/E$ by (12), regardless of the list of conjugates defining $B$. Thus this member lies in the disjoint $A_i,A_j$, a contradiction. We have proved $J$ elementary.

Put $R^+=\langle R_i:i=1,2,3\rangle$. Its image modulo $J$ is just the zero-sum part. Now $[R^+,J]\le E$ by (14) and abelianness of $J$. The quotient $R^+/J$ is binary, so we have a well-defined alternating bilinear commutator map
$$
                     \beta:(R^+/J)^2\longrightarrow J/E .
$$
It is invariant under every $b_i$ since these act trivially on $J/E$. Denote by $f_i(a)$ the triple with a zero at $i$ and the two other entries $a\in F$. For distinct $i,j,k$,
$$
 \begin{aligned}
 \beta(f_i(a),f_i(d))
   &=\beta(f_i(a),f_j(d))+\beta(f_i(a),f_k(d))\\
   &=0 .
 \end{aligned}
$$
The first equality uses $f_i=f_j+f_k$ and the last uses the transposition $b_i$ and binary addition. Therefore $R_i'\le E$. But $b_i$ centralizes $R_i'$ pointwise since $[R_i,b_i]\le Z_i\le Z(U_i)$, so
$$
                      R_i'\le C_E(b_i)=Z_i,\qquad
                         U_i'\le Z_i
$$
by (12). The contradiction to [TorusStrict, §5](TorusStrict.md) completes the proof.

### Checks on the two alternatives

* In §4 the lower bound of two on $|W_i:W_*|$ in logarithmic scale is never assumed. Even at its largest permitted value two, the fixed space argument forces $\dim W_*\le4$.
* The bilinear map in §5 is only on $R^+/J$, not on the whole of $R/J$. The diagonal summand can act nontrivially on $J/E$ without affecting the argument.
* The second alternative needs only a conjugate of $E$ lying in $U$ with $[U,E^h]\le Z$. The return in §3 yields a possibly different $h$ in $H$, where one only knows $[Q,E^h]\le Z$. Section 4 is what permits the normalizer choice.

## 6. At least eight translations

We prove the same exclusion for $q=2^n$ with $n\ge3$ odd. Use the full hypotheses of §3. For the coordinate image of $R$ on the $q+1$ labels we use the decomposition in [Interlock, §3](Interlock.md), as used in [ClassTwo, §3](ClassTwo.md). Namely the image is a direct sum of constant functions with values in a subspace of $\Sigma$ and **all** zero-sum functions with values in a subspace $F\le\Sigma$. This uses the binary permutation module of $\operatorname{SL}_2(q)$ on its lines.

First $W^+$ must be abelian. Otherwise the proof preceding (12) gives at every label an elementary group $B_i\le U_i$ with
$$
                      [B_i,U_i]\le Z_i,\qquad U_i=R_i B_i .
$$
Here $B_i$ is a conjugate of $E$ and covers all translations by the reciprocal natural actions of §3. Hence the translations at $i$ fix the entire image of $R_i$ in the coordinate space, since $Z_i\le E$ belongs to the common kernel $J=\bigcap_i R_i$. If $F\ne0$ that image contains a function supported with a common nonzero value on two labels different from $i$. Such a function cannot be fixed by the translations transitive on the $q$ remaining labels. Therefore $F=0$ and $R_i=J$ for every $i$.

For each $i$, $B_i$ fixes $\Phi(J)$ since its displacements on $J$ are central involutions. If $\Phi(J)\ne1$, a nonzero member in $\Omega_1 Z(J)\cap\Phi(J)$ is fixed by each $U_i$, contradicting the disjointness of the $A_i$. Thus $J$ is elementary, whence $U_i'\le Z_i$, impossible by TorusStrict, §5.

Now $W^+$ is elementary, and the return (6)–(7) holds. Repeat the comparison at (9) through the use of Subspace with the following dimensions.

* Each transported $W_i$ is well defined because $M=N_X(T)$ normalizes $Z$ and $U$, and $W^+$ is defined using $N_H(U)\cap N_H(Z)$. Thus all $W_i$ lie in $R$, and §2 forces $W_j\le U_i$ and pairwise commutation.
* The translations of $E^{h_i}$ in (7) are transitive on the other labels. Hence $W_j\cap Q_i=W_*$ by the same argument as in §4, choosing any two other labels.
* This time $Q_i\cap U_j$ has image of codimension at most $n+s$ on $Q_i/\Phi(Q_i)$ since $|T_i:R|=2^n$. Its total displacement under $W_j$ has dimension at most $n$ since it lands in the image of $Z_j$. Thus Subspace gives
  $$
                     2\log_2|W_i:W_*|\le 2n+s,\qquad
                        \log_2|W_i:W_*|\le n+1.                       \tag{15}
  $$

All lifts to $R$ of coordinate functions supported on two labels centralize $W_*$. Indeed each belongs to two distinct $R_i,R_j$ and $[W_*,R_i]\le Z_i$, $[W_*,R_j]\le Z_j$. This also applies to the common kernel $J$. Thus the preimage of the entire zero-sum summand centralizes $W_*$. For $r\in R_i$ the constant part of its image has value in $F$ by vanishing at $i$. It can be adjusted to vanish also at $j$ by adding a zero-sum function with values in $F$, using a third position to cancel the correction. Hence $R_i$ centralizes $W_*$ for every $i$.

Now $[R,U_i]\le R_i$ since both groups are normal in $T_i$. On $W_*$ the conjugations of $R$ and $U_i$ therefore commute. Since $[W_*,U_i]\le Z_i$ is centralized by $R$, the two difference operators on $W_*$ have zero product in either order. Thus $[W_*,R]$ centralizes every $U_i$, putting it in every $A_i$. Their intersection is trivial. We have shown
$$
                             [W_*,R]=1 .                              \tag{16}
$$

Use the module $V=W_i/Z_i$ at any fixed label. Since $T_i=R U_i$, (16) and (15) imply
$$
                        d_V(\Sigma)\le n+1.
$$
But $L=E/Z_i$ is a binary subspace of dimension $n$ fixed by $\Sigma$, with every nonzero member free for $P_i$. This forces
$$
                        d_V(\Sigma)\ge2n .                           \tag{17}
$$
Here is a direct proof, avoiding any assumption on inversion in $P_i$. Use the invariant triple $D$ of §1 for the whole of $\Sigma$. Choose two axes of $D$ with independent signs. On scalar extension to the field of order four, decompose into the orbits of the individual weights of $D$ under $\Sigma$. Write $m_O$ for the dimension of a single weight space on orbit $O$. Its common fixed space has dimension at most $m_O$ by projecting onto one position. For each of the two chosen axes the projection of $L$ onto the sum of the orbits nontrivial on that axis is injective by freeness. This remains injective on extending scalars. Consequently the sum of $m_O$ over those orbits is at least $n$ for each axis. But $|O|-1$ is at least the number of chosen axes on which its weights are nontrivial. For both axes the orbit has at least four positions by independence, and for one it has at least two. Hence the sum of $(|O|-1)m_O$, a lower bound for the fixed codimension, is at least $2n$. This proves (17), a contradiction.

**Conclusion.** In the strong elementary quotient setting with $[Z,P]=1$, the natural case of Gap is impossible. Thus every escaping $X$ over $T$ supplied by Primitive gives strict displacement on $E=\langle Z^X\rangle$, with $E\le U$ by CrossingAll. No assumption on $\Phi(U)$, $U'$, nilpotency class, multiplicities or the normality of a Sylow 2-subgroup of $K$ has been imposed.
