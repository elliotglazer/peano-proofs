# A constrained escape forces an almost simple quotient on the other side

Assume the local branch of B7 at a selected $p$, and let $M$ be a maximal 2-local containing $A_G(P)$. Suppose there is an escape over a triple, in the terminology of [Escape](Escape.md). Choose $X$ first maximizing $|X|_p$ among such escapes, then maximizing $|O_2(X)|$. Keep the notation
$$
 T\in\operatorname{Syl}_p(X),\ E\le T,\ E\cong C_p^3,\quad
 B=M\cap X,\ Q=O_2(M),\ L=O_{p'}(M),\ R=O_2(X),\ K=O_{p'}(X),
 \quad Y=X/K,\quad W=M/L .
$$
Here $E$ witnesses escape, so $E\le M$. We identify $T$ with its images in $Y,W$ using the $p'$-kernels. Write $\bar R=RL/L\le W$. Call $Y$ constrained if $C_Y(O_p(Y))\le O_p(Y)$.

**Theorem.** If $Y$ is constrained, $W$ is almost simple. Moreover $\bar R\ne1$ and $N_W(\bar R)$ has Sylow $p$-subgroup $T$ and normal $p'$-subgroup $KL/L$ with odd quotient $(KL/L)/\bar R$. The quotient by $KL/L$ is isomorphic to the point stabilizer $B/K$ in (8) of [Escape](Escape.md). In particular there is an extraspecial subgroup of order $p^3$ and exponent $p$ in $T$ normalizing $\bar R$. The socle of $W$ has the proper-section index under $K_C(G)$. These assertions provide a reduction before uniqueness, without assuming that $T$ is Sylow in $M$.

## 1. The shape of $T$

The new maximizing order retains $X=N_G(R)$, $T\le B$ and $K\le B$ by [Escape §2](Escape.md). In (3) there choose the Sylow 2-subgroup of $K$ invariant under all of $T$. Its normalizer contains $T$ and would contradict the second optimization if it escaped with larger core. Thus $K/R$ is odd. The same adjustment works in (4) for $T$-invariant 2-groups, which is all we need here. No stronger adjustment of the quantifiers in that statement is assumed.

Write $D=O_p(Y)$. The proof of (8) in [Escape §5](Escape.md), starting with the rank test on $D$, uses only constraint of $Y$ and $A_Y(T)\le B/K<Y$. We have
$$
 D=JZ(D),\qquad J=\Omega_1(D)\text{ extraspecial of order }p^3
 \text{ and exponent }p,\qquad T=DE,\quad |T:D|=p .
$$
The center $Z(D)$ is cyclic. Write $Z=Z(J)$, and let $A$ be the inverse plane of the transvection fixed line in $J/Z$. Then
$$
 \Omega_1 Z(T)=Z,\quad T'=A,\quad [A,T]=Z,\quad
 E\cap D=A,\quad C_T(A)' \le Z.                                    \tag{1}
$$
Indeed every member outside $D$ acts nontrivially on $J/Z$. All elements of order $p$ in $D$ lie in $J$, whose central order-$p$ line in $D$ is $Z$. The plane $E\cap D$ is centralized by $E$ and contains $Z$ by the full rank bound and centrality, so equals $A$. The commutators $[J,T]$ give $A$ by the transvection action and $J'=Z$. Commutators of a generator outside $D$ with $Z(D)$ lie in $Z$ since one may take that generator in $E$ and an order-$p$ automorphism of a cyclic $p$-group has differences in its order-$p$ line. This proves the derived and third term assertions. Finally $C_T(A)=Z(D)E$ since $C_D(A)=Z(D)A$, proving the last assertion. This calculation permits a nontrivial action on $Z(D)$.

The plane $A$ is the unique normal plane in $T$. In fact a normal plane contains $Z$ by the fixed point count, and modulo $Z$ is fixed pointwise by $T$. Its elements belong to $D$ since outside $D$ they do not even centralize $J$ modulo $Z$. Thus the unique fixed line on $J/Z$ proves uniqueness.

Put $B_0=B/K$. The group $O_{p'}(B_0)$ centralizes $D$ and hence is trivial. The normalizer and Sylow arguments of [Escape §3](Escape.md) therefore give
$$
       Q<R,\quad R\cap L\in\operatorname{Syl}_2(L),\qquad
       N_W(\bar R)=BL/L,\qquad B\cap L\le K .
$$
The assertions about $N_W(\bar R)$ follow from these identities and $K/R$ odd. If $R\le L$, then $Z\le T'$ is nontrivial and normal in $Y$, contradicting (3) of [Commutator](Commutator.md). Its proof uses (3) of Escape but no maximality beyond that already verified. Thus $\bar R\ne1$.

## 2. What if the other side has a $p$-core?

Set $U=O_p(W)$ and suppose $U\ne1$. By [Escape §1](Escape.md), $\bar R$ centralizes $U$ since it is $E$-invariant and $E$ has maximal rank. Hence $U\le N_W(\bar R)$, so $U\le T$. In particular $Z\le U$ by the fixed point count and (1).

We show $T$ must then be Sylow in $M$. By the action bound of [Commutator §1](Commutator.md), $Z\le T'$ acts trivially on both $L/Q$ and $K/R$. The rank checks are exactly those in its §2. Since $ZK\triangleleft X$, we have $ZR\triangleleft X$ by taking the characteristic Sylow in $ZK/R$, and $[R,Z]\triangleleft X$ as there. Also $[R,Z]\le R\cap L$ by $[\bar R,U]=1$. Consequently
$$
                 [R,Z]=[R,Z,Z]\le [L,Z]\le Q .
$$
For the equality, in the 2-group $R$ the action of $Z$ on $R/[R,Z]$ is trivial, so fixed representatives exist by orbit counting in each coset. Thus $R=C_R(Z)[R,Z]$ and the equality follows. Likewise $[R,Z]=[Q,Z]$. This group is nontrivial by $C_G(Q)\le Q$. Its normalizer contains $X$ and $N_M(Z)$, and escapes because $X$ does. By the first optimization $N_M(Z)$ cannot contain a larger $p$-subgroup than $T$. But $N_M(T)$ normalizes $Z$ by (1), so normalizer growth proves the assertion.

If $Z\triangleleft W$, then $ZL\triangleleft M$. Since $Z$ centralizes $L/Q$, the same characteristic Sylow argument gives $ZQ\triangleleft M$ and $[Q,Z]\triangleleft M$. The full normalizer of $[R,Z]=[Q,Z]$ would contain both $M$ and $X$, impossible by maximality. We have proved
$$
                U\ne1\ \Longrightarrow\
                    T\in\operatorname{Syl}_p(W),\qquad Z\not\triangleleft W . \tag{2}
$$

## 3. Excluding $U\ne1$

If $U$ is nonabelian then $1\ne U'\le A$ is characteristic in $U$ and contains $Z$ by normality in $T$. If $U'=Z$ we already contradict (2). Otherwise $U'=A$, and $[A,U]\ne1$ since $C_T(A)'\le Z$. But then $[U',U]=Z$ by (1), again characteristic in $U$. A nontrivial cyclic $U$ is likewise impossible since its unique order-$p$ subgroup would be $Z$.

We are left with $U$ abelian of rank at least two. Its rank cannot be three. In that case all order-$p$ elements of $C=C_W(U)$ lie in $\Omega_1(U)$ by the rank bound, so are central there. The [normal complement lemma](../../B7/Intersections.md) gives a characteristic normal $p'$-complement in $C$. This is impossible since $O_{p'}(W)=1$ and $1\ne\bar R\le C$.

Hence $\Omega_1(U)=A$ by uniqueness in §1. The group $C/U$ is nontrivial since $C$ contains $\bar R$. It has trivial $p$- and $p'$-cores by the transfer argument in [Escape §4](Escape.md). Let $F$ be the last derived subgroup of the preimage in $C$ of the socle of $C/U$. Then $F\triangleleft W$ is perfect and maps onto the product of the nonabelian simple factors. Each has order divisible by $p$, so $T\cap F$ is nontrivial by (2). Its normality in $T$ implies $Z\le T\cap F$. Now $F\cap U$ is a central $p$-group in $F$. Transfer in $F$ to the abelianization of $T\cap F$ sends a central element to its index power and is trivial by perfection. Consequently
$$
              Z\le F\cap U\le (T\cap F)'\le C_T(A)'\le Z .
$$
It follows that $Z=F\cap U\triangleleft W$, contradicting (2). This proves $O_p(W)=1$.

## 4. One simple factor

The socle of $W$ is a product of nonabelian simple groups of order divisible by $p$, since $O_p(W)=O_{p'}(W)=1$. The group $T$ is transitive on the factors. Indeed for each orbit product take a Sylow $p$-subgroup there normalized by $T$, by extending $T$ to a Sylow of its product with that orbit product. This gives a line centralized by $T$, hence contained in $E$ by full rank three and equal to $Z$ by (1). Two different orbit products cannot both contain $Z$.

There are at most three factors by the $p$-rank bound. More than one is thus possible only at $p=3$ with three isomorphic factors. But some odd prime $r\ne3$ divides their order by the [two-prime corollary in Volume II](../../Embedding/05-frobenius.tex#L129-L144). To recall its proof at this use, in a simple group of order $2^a3^b$ a central involution of a Sylow 2-subgroup has nontrivial 3-power class size. In the regular character identity at that involution, some nonprincipal irreducible has degree prime to three and nonzero integral value there. The class sum acts by an algebraic integer, its value being the class size times that character value divided by the degree. Rationality forces integrality. The degree therefore divides the character value, and the sign bound forces scalar action. This is impossible by faithfulness. Since $L$ can contain $r$-elements, we use a separate argument to lift the rank bound.

**Lifting lemma.** A group $H$ with an odd-prime elementary rank $r_r(H)\le2$ cannot have a section which is a product of three nonabelian simple groups, each divisible by $r$.

Indeed choose a minimal subgroup covering that product inside the given preimage, still denoted by $H$. This $H$ is perfect since its derived subgroup still covers. In the kernel $N$ every Sylow subgroup is normal in $H$, since its normalizer covers by Frattini. Thus $N$ is nilpotent. Factor out its normal $r'$-part, retaining the rank bound by Sylow lifting. Call the resulting group $H$ again and its kernel $V$, now an $r$-group. We may assume $V\ne1$, since the quotient has elementary rank at least three.

We show that at least two of the three factors have perfect lifts centralizing $V$. If $H$ centralizes $V$ this is immediate by taking last derived subgroups of preimages. Otherwise take a minimal $H$-invariant subgroup $J\le V$ with $[J,H]\ne1$. We have $[J,H]=J$. Indeed if $[J,H]$ is proper in $J$, it is fixed pointwise by $H$, making the map $h\mapsto[j,h]$ a homomorphism to an abelian group for each $j$, contrary to perfection and nontrivial action. For the abelianness here use $[J,H]\le V\le H$. As in [Commutator §1](Commutator.md), $H$ fixes $\Phi(J)$ pointwise, so $J$ has class at most two and exponent $r$. Either $J$ is elementary of dimension at most two, or $J/Z(J)$ has dimension at most two by the alternating-map estimate for rank two in that section. In the nonabelian case $Z(J)$ is fixed by $H$ and $[J,H]=J$ ensures nontrivial action on $J/Z(J)$.

The indicated linear action has degree exactly two and is irreducible, since a triangular group is solvable. It factors through $H/V$ since a normal $r$-subgroup has nonzero fixed vectors in characteristic $r$. At most one of the three simple factors acts nontrivially, as the centralizer of a nonscalar two-by-two matrix consists of polynomials in it. To see this choose a vector whose image is independent of it and observe that the value on the first vector determines a commuting map. Thus two factors act trivially. Any $r'$-element $h$ over their product centralizes $J$, since in the nonabelian case an action trivial on $J/Z(J)$ and $Z(J)$ has $r$-power order. In fact $h$ centralizes $V$. The group $J$ contains a plane, using the two-dimensional elementary case or a noncentral element and a central line. Every order-$r$ element of $C_V(J)$ belongs to $J$ by the rank bound, and hence is central there and fixed by $h$. Thus $h$ centralizes $C_V(J)$ by the automorphism lemma of [Intersections §3](../../B7/Intersections.md). Now $[V,h]\le C_V(J)$ by comparing conjugations of $J$ by $v$ and $v^h$, so iteration gives $[V,h]=1$. The perfect last derived subgroups over the two factors are generated by their $r'$-elements, since the quotient by these generators would be a perfect $r$-group. They centralize $V$, as required.

The two perfect lifts commute, since commutators lie in $V$ and each lift centralizes $V$. In each lift there is an order-$r$ element mapping nontrivially to its factor. Otherwise all elements of order $r$ in that perfect lift would be central, giving a normal $r'$-complement by [Intersections §3](../../B7/Intersections.md). The two elements and an order-$r$ element of $V$ now generate a triple, proving the lifting lemma.

Apply the lemma to the preimage of the three factors in $M$. When $p=3$ is selected, $r_r(M)\le2$ at every other odd $r$, so the three factors are impossible. We obtain a single simple factor. Its centralizer in $W$ is trivial, since a nontrivial normal centralizer would contain a minimal normal subgroup centralizing itself. The socle is a section of $M<G$, with its indexed answer available from $K_C(G)$. This completes the theorem.

## 5. Bounds and remaining input

All new operations are bounded on masks of subgroups, quotients and actions of size at most the ambient table order, with linear calculations in dimension two or on central elementary subgroups encoded by their elements. The maximal pair of orders and the second optimizations are bounded searches through the same masks. The only ordinary character input is the indicated involution-class corollary in Volume II, proved there using the finite constructions of [Odd Order, Chapter 3](../../OddOrder/03-characters.tex). Every transfer here is to an abelian quotient of a specified finite subgroup, with the index-power computation on central elements. These are uniform finite operations in $I\Sigma_1$.

The simple socle hypothesis above is on $W=M/L$, a quotient of a proper 2-local. It does not identify $G$. In particular, this argument leaves open the indexed almost simple possibilities carrying the $T$-normalized group $\bar R$, and addresses only the constrained choice of $Y$.
