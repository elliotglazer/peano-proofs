# A uniform gap above the natural action

Use the hypotheses of [Cyclic](Cyclic.md) and $N_G(T)\le H$ for $T$ Sylow in $H$ at two. Let $X$ be a minimal escaping subgroup over $T$ in an escaping 2-local as in [Primitive, §4](Primitive.md), and put
$$
 R=O_2(X),\quad M=X\cap H,\quad C=\operatorname{core}_X M,\quad
       Y=X/R,\quad W=T/R,\quad Z=\Omega_1 Z(T).
$$
Assume every nonidentity member of $Z$ has centralizer in $H$. Then
$$
                E=\langle Z^X\rangle\le\Omega_1 Z(R),
       \qquad C_E(W)=Z,\qquad C_X(E)\le C
$$
by $C_X(R)\le R$ and the centralizer hypothesis. Write $d(B)$ for codimension of the fixed space of a subgroup $B$ on $E$.

**Lemma.** One of these two assertions holds.

1. $Y=\operatorname{SL}_2(q)$ for $q=2^n$, $n$ odd, $M=N_X(T)$ is prime to three, and $E$ is the natural module. In particular $|Z|=q$ and $C_T(E)=R$.
2. Every nontrivial elementary $B\le W$ of rank $k$ satisfies
$$
                            d(B)\ge 5k/4 .                          \tag{1}
$$

The subgroup $B$ may be any elementary subgroup of this quotient. We need neither normality nor involutory lifts. The first assertion includes $q=2$. The proof will also show that if the first assertion fails, then $d(B)>k+2$ for $k\ge9$ and $d(B)>k+1$ for $k\ge5$.

## 1. Small ranks and the catalogue reductions

An offender on $E$, meaning $k>0$ and $d(B)\le k$, gives assertion 1 by [Primitive, §§1–3](Primitive.md) and [Natural, §3](Natural.md). These uses end before the introduction of $U$ in Natural, §3. They require centralizer containment for $Z^\#$ and strong embedding. In the absence of an offender the integer inequality $d(B)\ge k+1$ proves (1) through $k=4$. Assume henceforth $k\ge5$.

As in [Hyperplane, §2](Hyperplane.md) the solvable primitive case is impossible since its Sylow 2-subgroup has elementary rank at most two. With nonabelian socle the rows of order prime to three already give $d(B)\ge2k$ by the odd central-kernel and binary estimates there. For the other rows use precisely the catalogue exclusions there that precede any displacement calculation. The higher-dimensional rows are removed by elementary ranks or incompatible overgroups, and the odd linear and unitary small dimensions and remaining sporadic indices have 2-rank at most three including the allowed automorphisms. There is a single simple factor since its order is divisible by three. Thus the rows still to consider are the linear dimension-two and linear or unitary dimension-three rows at even field size. We verify the last two separately since normality in the Sylow group was used at that point of Hyperplane.

## 2. The two families of transvections in dimension three

Put $q=2^n$ for the parameter of the row. We use the action on $Y/(C/R)$, in which $W$ injects by $C\cap T=R$. In the unitary case the rank bound $k\le n+1$ follows from [EvenThree, §4](../../B6/EvenThree.md), since the outer Sylow subgroup is cyclic and all involutions of the inner Sylow lie in its centre. An inner involution of $B$ has displacement at least $2n$ by [ThreeModules, §4](../../B6/ThreeModules.md), enough for (1).

For the linear row $n$ is odd by the cyclic Sylow-three condition, and $n\ge3$ here. The inner Sylow group $U_0$ is upper unitriangular and $W$ contains a graph component, with $|W:U_0|=2$, by [EvenThree, §§1–3](../../B6/EvenThree.md). Its two elementary groups cut out by vanishing of the $12$ or $23$ entry have order $q^2$ and their intersection is $Z_0=Z(U_0)$ of order $q$. Every elementary subgroup of $U_0$ lies in one of these groups, since an involution is in their union. The graph component interchanges them. A member outside $U_0$ fixes $Z_0$ elementwise. Indeed it acts by a scalar there by the upper triangular and graph description in EvenThree, with no field component, and that scalar has 2-power order. If $B$ meets the outside then $B\cap U_0\le Z_0$ since the outside element centralizes it. All nontrivial inner involutions in $W$ have the same displacement $m\ge2n$ on $E$. They are conjugate in the simple factor, and the odd kernel allows adjustment between any two involutory lifts by Sylow conjugacy. The bound is (44) of EvenThree with the required dual constituents.

For $k\le n+1$ this proves (1). Otherwise $B$ is contained in one of the two elementary groups and meets $Z_0$ nontrivially by dimension. Let $B'$ be a conjugate by a graph component in $W$. Then $B$ and $B'$ share a nonidentity central involution $z$. Take $x\in B\setminus Z_0$, $y\in B'\setminus Z_0$. The two nonzero adjacent entries give $[x,y]\ne1$. Put $\delta=d(B)-m$. The fixed spaces of $B$ and $B'$ each have codimension $\delta$ in $C_E(z)$. Thus $y-1$ on $C_E(B)$ has rank at most $\delta$. The space $C_E(B)$ has codimension $\delta$ in $C_E(x)$, and the latter contains $(x-1)E$. Consequently $(y-1)(x-1)$ has rank at most $2\delta$. The same bound holds in the other order. Taking their difference gives
$$
                 m=\operatorname{rank}(yx-xy)\le4\delta ,
$$
since multiplication by an invertible operator converts this difference to a commutator minus identity. We obtain $d(B)\ge5m/4\ge5k/4$ by $k\le2n$. This proves (1) in both dimension-three cases.

## 3. The binary rank of a translation

For the last row the odd kernel vanishes by [Primitive, §3](Primitive.md). The point stabilizer is $M/R$ by maximality and double transitivity, and strong embedding forces $n$ odd since opposite stabilizers contain the torus of order $2^n-1$. Thus no field 2-group remains. We have $Y=\operatorname{SL}_2(q)$ and $W$ the translations, $q=2^n$, $n\ge k\ge5$. Also $C_E(Y)=0$, since $C_E(Y)\le Z$ and $3\mid |Y|$ whereas $M$ is prime to three.

Here is the module calculation over $F=\mathbf F_q$. The simple $FY$-modules are
$$
                     \bigotimes_{i\in I} (F^2)^{(2^i)}
                 \qquad (I\subseteq\{0,\ldots,n-1\}).              \tag{2}
$$
The superscript raises matrix entries to a power. To check exhaustion, apply the coefficient proof of [the polynomial-module lemma, §§1–2](../../RankResearch/wr-borel.md) with the following details at two. Use the identification $Y=\operatorname{PGL}_2(q)$ by the unique square-root normalization of a determinant. Put $a=\sum_{i\in I}2^i$, $2m\equiv a\bmod(q-1)$. On all invertible matrices the indicated tensor has determinant twist $-m$. It identifies with the span of $X^{a-b}Y_0^b$ over the subsums $b$ of $a$, by multiplying the monomials for the different digits. The powers $(X+tY_0)^a$ span these monomials by the binomial identity in characteristic two and interpolation at all $q$ field elements, since $a<q$. The upper translations have just the fixed line $F X^a$ by the same interpolation, proving simplicity. Its diagonal weight is $m$. The two weights coinciding at $a=0,q-1$ give the trivial and augmentation modules of dimensions 1 and $q$.

In any simple module take an upper-translation-fixed diagonal eigenvector $v$ of weight $m$. If $m=0$ the permutation module on the projective line maps onto this module. It splits as constants and simple augmentation by the fixed-space argument of [Hyperplane, §3](Hyperplane.md). For $m\ne0$ choose a lower-translation-fixed functional $\varphi$ with $\varphi(v)=1$. If every such functional killed $v$, a nonzero one would pick out just the opposite vector in the spanning list of $q$ lower translates and the opposite vector. Its translates would force independence of the list, making the sum functional on the first $q$ positions lower-translation-invariant and nonzero on $v$. Average $\varphi$ to diagonal weight $m$ on its inputs. It now vanishes on the opposite vector since $m\ne-m$. Triangular elimination gives $\varphi(gv)=\det(g)^{-m}g_{11}^a$ for $1\le a\le q-2$ in the required congruence. Replacing $v$ by its translates identifies the module with the above polynomial span by the first row of $g$, as in the coefficient proof. This establishes (2).

On a simple module for a nonempty $I$ of size $u$, a nonidentity translation has rank $2^{u-1}$ after subtracting the identity. Indeed each natural twist restricts to the regular module of this involution and a tensor with a regular module is free over that group. On the latter assertion one can transfer the other action to the coefficient vector by $g\otimes v\mapsto g\otimes g^{-1}v$. Frobenius on the scalars in $F\otimes_{\mathbf F_2}E$ rotates the digit sets and preserves composition multiplicities. If a set has orbit length $f$, put $l=n/f$. Then $u$ is a multiple of $l$, which is odd. Its orbit costs at least
$$
                             f\,2^{u-1}
$$
in displacement on $E$ by passage to the composition factors. At $u\ge2$ this is at least $4n/3$. For $l=1$ the bound is $2n$, and for $l\ge3$ use $2^{l-1}\ge4l/3$. Two occurrences of the orbit with $u=1$ cost at least $2n$ as well.

## 4. A possible trivial quotient

It remains possible that there is a single orbit with $u=1$ and no other nontrivial composition factors. A simple nonzero binary submodule $N$ of $E$ is nontrivial by $C_E(Y)=0$. Over $F$ it is semisimple, as can be seen by taking the sum of the Frobenius translates of a simple $FY$-submodule. This sum is defined over the binary field by row reduction and hence is the whole scalar extension of $N$. At least one summand is nontrivial, so all $n$ natural twists occur and there are no trivial summands. Thus $E/N$ has only trivial composition factors. It has trivial action since the image would be a 2-group and $Y$ is perfect, being generated by upper and lower translations which are commutators with diagonal matrices.

If $E/N\ne0$, then $Z$ has a nonzero image there by generation of $E$. Averaging its representative under the torus gives a vector of $Z$ fixed by $M/R$ with the same nonzero image. It defines a map from the projective-line permutation module into $E$ with nonzero composite to $E/N$. This is impossible, since the constant summand maps to zero in $E$ and the simple nontrivial augmentation has no map to a trivial module. Hence $E=N$. Each natural twist has translation-fixed line and dimension two, giving $d(W)=n$. This is the offender already excluded. A module with only trivial factors was impossible from the outset by the kernel condition.

Thus (1) holds in all remaining cases. The last strict estimates in the statement follow by comparing $5k/4$ with $k+2$ and $k+1$, respectively.
