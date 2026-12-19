# The three labels in the fixed Frattini case

This completes [Interlock, §2](Interlock.md) at $q=2$. We have $s=3$, $X/R=S_3$ and the three labels $i,j,k$. For each $i$, write
$$
      U_i,\ T_i,\ H_i,\ R_i=R\cap U_i,\quad
          A_i=\Omega_1 Z(U_i),\quad Z_i=\Omega_1 Z(T_i)
$$
as in that note. The lines $Z_i$ are the three subgroups of order two of $E$ in the natural action. We have $E\le R_i$ for each $i$ by (5) of Interlock. In fact $\Omega_1 Z(R)=E$. Indeed $T/R$ has order two, and its fixed space on $\Omega_1 Z(R)$ has dimension one since $Z$ has order two. The dimension is thus at most two, by the square-zero operator for an involution.

## 1. The common quaternion centre

For distinct $i,j$, by (4) of Interlock and $s=3$ we have
$$
    |U_i:R_i|=2,\quad |R_i:R_i\cap R_j|=8,\quad R=R_iR_j .          \tag{1}
$$
The first two indices follow since their product is at most sixteen and $R_i\cap R_j$ is elementary. The last follows from $|R:R_j|=8$. Moreover any of the central products $F_*$ of Interlock, §1 at $i$ satisfies
$$
          |F_*:F_*\cap R_i\cap R_j|=16,\qquad
           R_i=(F_*\cap R_i)(R_i\cap R_j).                          \tag{2}
$$
Indeed it meets the same upper and lower bounds, so has full images in both steps of the index count. Put $J=\bigcap_i R_i$. If $a\in A_i\cap J$ then for $j\ne i$
$$
                   [a,R_j]\le A_i\cap\Phi(U_j)=1.
$$
Here $R\le T_i$ normalizes $A_i$, and $a\in U_j$. The intersection is trivial by the two different local centralizer containments in Interlock, §1, using both hypotheses (1) there. Since $a$ also centralizes $R_i$, (1) gives $a\in E$. We have $E\cap A_i=Z_i$ by the natural action. Therefore
$$
                            A_i\cap J=Z_i.                            \tag{3}
$$

Fix label $i$, omitting its subscript on $U,T,A,Z$. In $P$ choose an elementary triple $B$ invariant under $\Sigma$ with $\Sigma$ inducing all diagonal signs on $B$. This is supplied by [Elementary, §1](Elementary.md) since the rank of the faithful elementary action is three. Specifically take the elements killed by three in the invariant self-centralizing abelian subgroup there. Put $F=[U,B]$ and $V=F/Z(F)$ as in Interlock. These are stable under $T$, since $B$ is stable under $T_1$, $U=F C_U(B)$, and $F$ is normal in $U$. Here $\Sigma$ acts on $V$ via $T/U$ because $U$ acts trivially.

Every nonzero square in one of the weight summands of $V$ from Interlock, §1 is the involution of a quaternion group in $F$, by the single-plane construction there. It belongs to $A$ by (3) of Interlock. Each such quaternion group meets $R_i$ in index at most two, hence contains an element of order four in $R_i$. Its central involution thus lies in $\Phi(R)$, which is contained in $J$ since the three label quotients are elementary. By (3) that involution is the unique nonidentity member of $Z$. As the summands commute on lifting, all squares of $F$ lie in $Z$, and then so do all its commutators by the square identity. We have proved
$$
          Z(F)=F'=Z,\qquad V\text{ a nondegenerate binary
          quadratic space with square form }Q .
$$
Nondegeneracy refers to the polar form.

By (2) an element $x\in F\setminus R_i$ exists. It interchanges $j,k$ since it is a transposition on the labels, and it fixes $F/Z$ pointwise. As $Z\le J$, it follows that $F\cap R_j=F\cap R_k$ and
$$
      |F:F\cap J|=16,\qquad
      D_0=(F\cap R_i)/Z\text{ a hyperplane in }V,\qquad
      D_1=(F\cap J)/Z\text{ totally singular}.                       \tag{4}
$$
Here $J$ is elementary, so $\dim D_1=\dim V-4$ is at most half the dimension of $V$ by nondegeneracy. Faithful action of $B$ needs at least three opposite weight pairs. Thus $\dim V=6$ or $8$.

## 2. The displacement forms force the regular module

We have $R/R_i=\Sigma$, and for each $\sigma\in\Sigma$
$$
                       [D_0,\sigma]\le D_1.                          \tag{5}
$$
Indeed $[F\cap R_i,R]\le F\cap R'\le F\cap J$. The function
$$
                          f_\sigma(v)=Q(v^\sigma+v)
$$
is a linear functional on $V$. Its polar form vanishes since the isometry $\sigma$ squares to the identity, so the two cross terms cancel and the two diagonal terms cancel. By (4)–(5) all the $f_\sigma$ vanish on $D_0$. Hence their nonzero members are identical.

Index the opposite weight pairs on $B$ by the corresponding pairs of ternary vectors, with coordinates dual to the independent sign axes. A weight supported on $a$ coordinates has orbit length $2^{a-1}$ on the pairs. Every such orbit has constant multiplicity. In particular there are at least three distinct pairs by faithfulness and the sum of the multiplicities is at most four. At least two pairs have multiplicity one.

On a multiplicity-one plane for a weight pair $\{\lambda,-\lambda\}$, the restriction of $f_\sigma$ is nonzero precisely if $\sigma$ sends $\lambda$ to $-\lambda$. In fact this plane has all three nonzero vectors of square one, by the transitive action of order three and nondegenerate polar form on this summand. An exchange of the two weights acts nontrivially on the plane. If $\sigma$ fixes $\lambda$ it acts trivially there, since the centralizer of the order-three action in $\operatorname{GL}_2(2)$ has odd order. If it moves the pair to a different one, the plane and its image are orthogonal and their equal square contributions cancel.

The element inverting all of $B$ therefore gives a functional nonzero on every multiplicity-one plane. Any two such planes have weights of identical support. Otherwise a sign negative on all coordinates of one support and positive on some extra coordinate of the other distinguishes their two inversion conditions, contrary to the common nonzero functional. The pairs of any one support form a single orbit. Consequently there are either four multiplicity-one pairs on the full support, or two on a common two-coordinate support and one further pair of multiplicity two on the remaining coordinate. These exhaust the counts since there are at least three distinct pairs and the orbit sizes are powers of two.

In the second case take $\sigma$ inverting just the two coordinates of the common support. It gives the nonzero functional, but on the remaining summand its action commutes with $B$. Its functional there is therefore a $B$-invariant linear functional, necessarily zero since the summand has no trivial weight. This entire summand thus belongs to $D_0$. A vector $v\in E\setminus Z$ centralizes $F\cap R_i$, and can be written $v=f c$ with $f\in F$, $c\in C_U(B)$. The last summand is nondegenerate and orthogonal to the others. Thus $fZ$ has zero projection there. The third coordinate subgroup of $B$ consequently fixes $fZ$ and hence $f$, since $Z$ is fixed and the action has odd order. It fixes $v$, contradicting the $3'$-centralizer statement of Interlock, §2.

We are left with the four multiplicity-one pairs supported on all three coordinates. Over $\mathbf F_4$ the eight individual weight lines are permuted regularly by $\Sigma$. Choosing a vector on one line and translating gives the regular module. In particular each nonidentity $\sigma$ has displacement and fixed-space dimension four, also over the binary field. Further, $D_0$ is the augmentation submodule and $D_1$ is its product with the augmentation ideal. Indeed after scalar extension the group algebra of $\Sigma$ is
$$
          \mathbf F_4[X_1,X_2,X_3]/(X_1^2,X_2^2,X_3^2)
$$
using $X_i=\sigma_i-1$ for independent generators. The invariant hyperplane $D_0$ contains the augmentation ideal and therefore equals it. By (5) the square of this ideal belongs to $D_1$, and both have dimension four. In particular $\Sigma$ acts faithfully on $D_1$, since any nonidentity element can serve as $\sigma_1$ and $X_1 X_2 X_3\ne0$.

## 3. The entire kernel is extraspecial

Use these conclusions at each label, writing $F_i$ for its copy of $F$. We have
$$
                         [J,R_i]\le Z_i .
$$
In fact $R_i$ is generated by $F_i\cap R_i$ and the elementary group $R_i\cap R_j$ containing $J$, by (2). And $[U_i,F_i]\le Z_i$ since $U_i=F_i C_{U_i}(B_i)$. It follows that $C_J(R_i)=E$. For if $a\in J$ centralizes $R_i$ and $b\in R_j$, write $b=x y$ with $x\in R_i$, $y\in R_k$ by (1). Then $[a,b]=[a,y]\in Z_j\cap Z_k=1$. Thus $a$ centralizes $R$, giving $a\in E$ since $\Omega_1 Z(R)=E$. The reverse inclusion holds by $E\le J$.

The commutator map of $J$ against $R_i$ thus gives $|J:E|\le8$, since the values are in the central group $Z_i$ of order two and it factors through $R_i/(R_i\cap R_j)$ there. But $|F_i\cap J|=2^5$ by (4) and $\dim V=8$. Consequently $J=F_i\cap J$ for **each** $i$. Now any member of $R_i\cap R_j$ centralizes $J$, so has trivial image in $R/R_k$ by the faithful action on $(F_k\cap J)/Z_k$ just proved. Thus $R_i\cap R_j=J$. Equation (2) gives $R_i=F_i\cap R_i$, and $F_i$ maps onto $U_i/R_i$. Hence
$$
                                  U_i=F_i .
$$

## 4. Final lift

Return to the original label. An involution $y\in T\setminus U$ has the form $u t$ with $t\in T_1$ and $u\in U$. Choose $T_1$ in $N_H(U)\cap N_H(P)$ as in Bridge. Then $t^2$ belongs to $C_U(P)\le C_U(B)=Z$. The action of $t$ on $U/Z$ is a nonidentity member of the regular $\Sigma$-action. Since $y$ is an involution, $uZ$ is fixed by $t$ and hence is in $[U/Z,t]$ by equality of the two dimensions. Conjugating $y$ by a member of $U$ therefore puts it in $Z t$. But $Z t$ normalizes $P$ by the chosen lift and (1) of Interlock.

Thus every involution projecting nontrivially to $\Sigma$ is conjugate within $H$ into $N_H(P)$, preserving its support on all top signs. There are independent top signs by faithfulness of $\Sigma$. For any two, the two mixed types both occur by [Both](Both.md). Their supports are incomparable, contrary to [Lifts, §2](Lifts.md). This excludes the case of three labels and completes the proof in Interlock.
