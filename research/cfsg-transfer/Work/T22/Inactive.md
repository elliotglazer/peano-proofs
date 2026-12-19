# 22.4. Inverting a hidden prime on the escaping module

Let $p\ge5$, write $Q=O_2(H)$ and use the notation of [PROJECT](PROJECT.md) and [N](../T26/Normalizer.md) at this prime. All that is required here from $H$ besides the rank and containment assumptions is the following action configuration. Let $U=T\cap O_{p'}(H)$ and $A=\Omega_1 Z(U)$. Let $P\le H$ be a $p$-group, $T=UT_1$, with $P,T_1$ normalizing $U$, $T_1$ normalizing $P$, and $T_1/(T_1\cap U)=S=T/U$ acting faithfully on $P$. Thus $UPT_1/U=P\rtimes S$. Put $\sigma:T\to S$. We assume
$$
                        r_p(C_P(A))\ge2.                           \tag{1}
$$
No requirement of abelianness of $P$ or $S$ is made. Put $Z=\Omega_1 Z(T)\le A$, where the inclusion follows by $C_H(Q)\le Q\le U$. Thus every nonidentity member of $Z$ is controlled, in the sense that its centralizer in $G$ lies in $H$. Also $N_G(T)\le N_G(Z)\le H$ by the plane in (1).

Choose a minimal escaping $X$ over $T$ as in N, write $M=X\cap H$, $R=O_2(X)$, $C=\operatorname{core}_X(M)$, $Y=X/R$, $W=T/R$, and set
$$
                       E=\langle Z^X\rangle .
$$
Since $C_X(R)\le R$, $E\le\Omega_1 Z(R)$. Its centralizer in $X$ lies in $C$ by control of $Z$, so $C_T(E)=R$. In this note assume the lower bound M1 of [Module](../T26/Module.md). In particular an elementary group of rank $j$ in $W$ has fixed codimension at least $j$ on each nontrivial simple binary $Y$-module. For that application the kernel in $Y$ lies in $C/R$ by the unique maximal subgroup over $W$.

**Proposition 22.4.** Either $E\le U$, or there is an elementary subgroup $B\le W$ with the following properties, where $d=r_2(B)$ and $m=\min\{j>0:2^j\equiv\pm1\bmod p\}$.

1. $E$ is a simple nontrivial binary $Y$-module, $d\ge2m\ge4$, and $d_E(B)=d+1$. Also $B$ is normal in $UR/R$.
2. $[E,B,B]\ne1$ and $[E,B,B,B]=1$. There is a hyperplane $E_0\ge E\cap U$ with $[E_0,B,B]=1$. Also $[E,B]/[E_0,B]$ has dimension $d$.
3. $E\cap U$ is a proper $M$-submodule, of codimension at most $r_2(S)$, hence at most three if $P$ has elementary rank three by [22.1](Sectional.md).

This is a variant of [CrossingAll](../../HighRank/three/CrossingAll.md) for a larger prime and a possibly nonabelian Sylow image. In particular $B$ need **not** be normal in $W$.

## 1. A visible inversion is impossible

Suppose $E\not\le U$, and let $I=\sigma E\ne1$, an elementary group. First $I$ must act trivially on $\bar P=P/C_P(A)$. Otherwise choose an involution $s\in I$ moving $\bar P$. In an $I$-invariant self-centralizing abelian normal subgroup of $\bar P$ take an element $\bar a$ of order $p$ on which $I$ acts through a nontrivial sign with $s$ negative. This choice follows from the elementary part of [22.1](Sectional.md) applied to the image of $I$. Write $e\in E$ over $s$, and $D=[A,\bar a]$. The involution $e$ interchanges the opposite nontrivial weights, so
$$
               [D,e]=C_D(e),\qquad D=[D,e]+[D,e]^{\bar a}.
$$
These identities follow by scalar extension, since on each pair the fixed graph and its translate by the two distinct eigenvalues are complementary. But $[D,e]\le E$ by normality of $E$ in $T$. Each positive member of $E$ for the sign centralizes $[D,e]$ and commutes on $A$ with $\bar a$, so centralizes $D$. Thus $d_E(DR/R)\le1$. On the other hand $r_2(DR/R)\ge\frac12\dim D\ge2$ because $R$ centralizes $e$, and the nonempty set of weights contains a full orbit of powers of two and negatives, of size $2m$. This contradicts M1 on $E$.

Now choose a simultaneous sign vector $a$ of order $p$ in the order-$p$ layer of an $I$-invariant self-centralizing abelian normal subgroup of $P$, with some $s\in I$ negative. This uses faithfulness on $P$. Then $a\in C_P(A)$ since $I$ centralizes $\bar P$. Let $e\in E$ be over $s$ and let $E_0$ be the positive hyperplane for $a$. Members of $E$ normalize the action of $a$ on $A$, and their representatives in $T_1$ normalize $\langle a\rangle$ itself. We never assume the latter property of $e$.

## 2. A class-two group

Put $L=[U,a]\ne1$ and $D=L\cap E$. Nontriviality follows from $C_G(U)\le U$. The group $L$ is normal in $U$ and normalized by $E$ since $E$ acts through the indicated representatives modulo $U$. We have $U=L C_U(a)$ and $L=[L,a]$ by coprime action. To see these assertions directly, each coset of $L$ in $U$ is fixed by $a$ and has $2$-power size, so has a fixed point. The first assertion follows and commutation of these fixed factors with $a$ gives the second. In particular $a$ acts without fixed vectors on each nonzero abelian elementary quotient of $L$ on which it acts, by the surjectivity of its difference map.

We claim that
$$
                            L=DD^a.                                \tag{2}
$$
Indeed on $L/(\Phi(L)[L,U])$ the operator $e$ inverts the action of $a$. Its differences land in the image of $D$ since $[L,e]\le L\cap E$. The same two-graph computation as in §1 proves spanning by that image and its $a$-translate. Both $D,D^a$ are normal in $U$. If $DD^a<L$, the nonidentity $2$-group $L/DD^a$ has nonzero Frattini quotient, whose coinvariants under $U$ are nonzero by the fixed-vector argument on its dual. This contradicts the spanning, proving (2).

Thus $L'\le D\cap D^a\le Z(L)$ is elementary, and $V=L/L'$ is elementary as well. Here $L'$ denotes the derived subgroup. On $V$ the action of $U$ commutes with $a$ since $U=L C_U(a)$. Therefore $e$ inverts the action of $a$ there. The image $\bar D$ of $D$ is precisely $[V,e]=C_V(e)$ by $[L,e]\le D$ and the abelianness of $E$. We have $V=\bar D\oplus\bar D^a$.

## 3. A lower bound on the multiplicities

Commutation gives a bilinear map $\beta:V\times V\to L'$. Extend scalars to a splitting field for $\langle a\rangle$, writing the weights additively in $\mathbf F_p$. No zero weight occurs in $V$. For $x\in V_\lambda,\ y\in V_\mu$,
$$
                 0=\beta(x+x^e,y+y^e).
$$
The four summands have respective weights $\lambda+\mu,\lambda-\mu,-\lambda+\mu,-\lambda-\mu$. If $\mu\ne\pm\lambda$ they are distinct, hence all summands vanish. If $\mu=\pm\lambda$ the nonzero weights in this list still occur singly. Thus only opposite weights can have nonzero pairing. This proves $[L',a]=1$. For $\mu=-\lambda$ the two remaining terms give $\beta(x,y)=\beta(x^e,y^e)$. The same proof works with every negative member of $E$ in place of $e$. Since these generate $E$, the whole of $E$ centralizes $L'$.

In fact $Z(L)=L'$. Otherwise the action of $a$ on $V$ has no fixed vector, so its action on $Z(L)$ has a nontrivial moving factor. This abelian moving factor $[Z(L),a]$ has no nontrivial $a$-fixed point by the coprime decomposition, and is normalized by $C_U(a)$. Its involutions together with the identity have a nonzero fixed vector under $C_U(a)$. This is a member of $A$ since it centralizes $L C_U(a)=U$, contradicting $a\in C_P(A)$.

Now $\beta$ has zero radical. Moreover on each weight space $V_\lambda$ the map
$$
                (x,y)\longmapsto \beta(x,y^e)
$$
is alternating and has zero radical. Indeed the square map $q:V\to L'$ is quadratic with polar map $\beta$ by class two and elementary $L'$. Its extension to the splitting field is zero on each $V_\lambda$ by homogeneity and the trivial action of $a$ on the target, since twice a nonzero weight is nonzero. Also it vanishes on $\bar D$ after scalar extension by elementary abelianness of $D$ and vanishing of the polar form there. Thus $q(x+x^e)=0$ gives $\beta(x,x^e)=0$. The radical assertion follows from the opposite-weight conclusion and invertibility of $e$. In particular each nonzero weight space has dimension at least two.

Consequently $d=\frac12\dim V$ satisfies $d\ge2m$, since the weights are closed under doubling and negatives, giving at least $2m$ distinct weights. This proves the lower bound including the case $p=5$ where $m=2$.

## 4. The elementary group in $W$

We have $L'\le R$ by $C_T(E)=R$. Also $L\cap R=D$ since $D\le E\le R$, and every member of $L\cap R$ fixes $e$ and therefore projects into $\bar D$. It follows that $B=LR/R$ is elementary of rank $d$.

Each $b\in E_0$ fixes $V$ pointwise since it commutes with $a$ there and fixes $\bar D$. Write $b=lct$ with $l\in L,\ c\in C_U(a)$ and $t$ a representative in $T_1$ centralizing $a$. Then $ct$ centralizes $a$ and acts trivially on $V$, hence acts trivially on $L$. Indeed $v\mapsto[v,ct]$ is a homomorphism into the central subgroup $L'$ and is constant on $a$-orbits by §3. It vanishes by $L=[L,a]$. Thus $b$ acts on $L$ as conjugation by an element of $L$ whose vector is perpendicular to $\bar D$. That perpendicular space is $\bar D$ because $\bar D,\bar D^a$ are complementary totally isotropic spaces for a pairing with zero radical. This bounds the image of $E_0$ on $L$ by $2^d$, giving $d_E(B)\le d+1$.

The same calculation gives $[E_0,L]\le L'$. Since $D\le E_0$ and $L=DD^a$, we have $[E_0,L]=L'$. Also $[E,L]=D$ by the projection onto $\bar D$ from $[L,e]$. Therefore $[E,B,B]=L'\ne1$, $[E,B,B,B]=1$ and the quotient in the statement has dimension $d$. Since $C_D(L)=L'$ and $[E_0,L]\le L'$ while $[L,e]$ maps onto $\bar D\ne0$, $d_E(B)=d+1$ follows. Normality of $L$ in $U$ gives the last assertion of part 1.

There is additional structure for use in a primitive calculation. The map
$$
                  \gamma:B\times B\to L',\quad
                         (b,c)\mapsto [e,b,c]
$$
is alternating bilinear with zero radical. On scalar extension identify $B=V/\bar D$ with the sum of one weight space $V_\lambda$ from each opposite pair. On two such summands the map is zero for distinct pairs, and is $(x,y)\mapsto\beta(x^e,y)$ on one summand by §3. Thus every nonzero binary linear functional $\theta$ on $L'$ gives an alternating form $\theta\gamma$ of positive rank divisible by $2m$. Indeed $\gamma$ spans $L'$, each summand has even rank by alternating elimination, and the $m$ pairs in each doubling orbit have equal rank by Frobenius. The ranks are independent of the choice between the opposite representatives since their classes agree via $e$.

Consequently $[E,B_1,B_1]=L'$ for any hyperplane $B_1\le B$. Otherwise one such form would have an isotropic hyperplane, impossible at rank at least four. For $1\ne b\in B$ one has
$$
            d_E(b)=1+\dim\gamma(b,B)\le 1+d-m.
$$
Indeed $E_0$ acts on $L$ through the inner actions of $D$, with the full range supplied by $D\le E_0$. The difference by $e$ gives the extra dimension modulo $L'$. For the upper bound, after extension the kernel of the map $\gamma(b,\cdot)$ contains at least one dimension in each of the at least $m$ nonzero summands, by alternation.

## 5. Simplicity

By M1 and $d+1<2d$, $E$ has only one nontrivial simple factor. There is at least one since $C_E(X)\le Z$ and control forces $C_E(X)=1$. Nor can $E$ have a nonzero trivial quotient. Indeed $E$ is generated by translates of $Z$, so such a quotient receives some nonzero vector from $Z$ itself. Sum its translates over the odd number of cosets $T\backslash X$ to get a nonzero $X$-fixed vector in $E$. A composition series now forces $E$ simple. Finally $E\cap U=E\cap K$ for $K=O_{p'}(H)$, so this is an $M$-submodule, without assuming $M$ normalizes $T$. The claimed bound follows from the elementary image $I$.

## Scope and transfer

The result narrows the alternative $E\not\le U$ to a binary module with a nonquadratic action at fixed codimension at most $d+1$. It does not itself eliminate that alternative. All subgroups are realized in the original table or its displayed quotients. Scalar extension may use the field of $2^{\operatorname{ord}_p(2)}$ elements, at most $2^{|G|}$, with construction by the finite-field procedures of the project. Weight spaces, commutator maps and quadratic forms on the resulting spaces have arrays of length bounded by a fixed polynomial in $|G|$ over this field. Extension of the quadratic map uses its values on a basis and the polar values on distinct basis pairs, so its identities above also hold over that field by bilinearity and homogeneity. All of these manipulations, including the orbit sum and the two-graph calculation, are bounded primitive recursive operations in the finite-table interpretation. Only the upstream applications N and M1 require catalogue inputs. Their sections are sections of a proper maximal $2$-local containing $X$.
