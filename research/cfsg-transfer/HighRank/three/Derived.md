# The derived subgroup must move

Work in the strong elementary quotient setting of [TorusStrict](TorusStrict.md), with all the local containment, rank and catalogue hypotheses of [Primitive, §4](Primitive.md). Thus $H$ is a strongly 3-embedded maximal 2-local,
$$
   K=O_{3'}(H),\quad H/K=P\rtimes\Sigma,\quad
       r_3(P)=3,\quad \Sigma=C_2^s,\quad s=2\text{ or }3.
$$
Use the lifts $P,T_1,U,T$ of [Bridge, §1](Bridge.md), so $P$ is Sylow at three, $U$ is Sylow at two in $K$, $T=UT_1$ is Sylow at two in $H$, and $A=\Omega_1 Z(U)$ is a binary module for $UPT_1/U=P\rtimes\Sigma$. Put $Z=\Omega_1 Z(T)$.

**Theorem.** We have
$$
                         [P,U']\ne1 .
$$
Together with (7) of [ClassTwo](ClassTwo.md) this gives both a nontrivial fixed subgroup and a nontrivial moving subgroup on $U'$. In contrast to the earlier fixed-Frattini result, $P$ is allowed to move the squares of elements of $U$. The class of $U$ is unrestricted.

## 1. A small estimate for abelian operators

Let $D$ be an abelian 2-group acting faithfully on a binary space $W$. Suppose $d_W(D)\le3$, and every nontrivial elementary subgroup $B$ of $D$ satisfies $d_W(B)>r_2(B)$. Then
$$
                      D\ne1\quad\Longrightarrow\quad
                             d_W(D)>\log_2|D| .                      \tag{1}
$$
For an element of order at least eight some Jordan block has length at least five, costing at least four. For $c$ of order four, displacement by $c^2$ is at least two. Thus with $N=c-1$ the rank of $N^2$ is at least two, while the rank of $N$ is at most three. The only possibility is one block of length four and otherwise trivial blocks. Consequently $C_W(D)=\ker N$. Write the block basis with $Ne_i=e_{i-1}$ for $i=2,3,4$ and $Ne_1=0$.

If $b$ is an involution of $D$, let $L=b-1$. It kills $\ker N$ and commutes with $N$. Hence
$$
         L e_4=a e_3+b_0 e_2+v,\qquad v\in\ker N.
$$
There is no $e_4$ coefficient since $N^3 L e_4=L e_1=0$. Applying $L$ again and using commutation gives $a^2=0$ on the $e_2$ coordinate. Thus $L e_2=N^2 L e_4=0$, so every involution fixes $e_2$ in addition to $\ker N$. The elementary subgroup of elements of order at most two has fixed codimension at most two, hence rank at most one. Then $D$ is cyclic and has order four, giving (1). This and the elementary case exhaust the possibilities.

## 2. The fixed and moving factors

Suppose $P$ fixes $U'$ pointwise. We have $U'\ne1$ by [Lifts, §3](Lifts.md). In particular $C_A(P)\ne0$, by taking an involution in $Z(U)\cap U'$. For every $B\le P$ write
$$
                       F_B=[U,B],\qquad C_B=C_U(B).
$$
Then $U=F_B C_B$ with $[F_B,C_B]=1$, and $F_B$ has class at most two. Indeed $F_B$ centralizes $U'$ by comparing the conjugations of elements and their $B$-translates there. Hence for each $c\in C_B$ the map $f\mapsto[f,c]$ on $F_B$ is a homomorphism into $U'$ constant on $B$-orbits. Thus it vanishes since $F_B=[F_B,B]$. In particular
$$
                 Z(F_B)\le Z(U),\qquad [F_B,U]=F_B'\le Z(U).         \tag{2}
$$
Here and below $F_B'$ denotes the derived group, not a second commutator with $B$.

For $Q=O_2(H)$ and $V=\Omega_1 Z(Q)$ we have $[V,U]\le U'$. Therefore if $P$ moves $A$, [TransferLine](TransferLine.md) gives $r_3(C_P(A))\ge2$ and excludes every transvection on $A$ acting nontrivially on the image $\bar P=P/C_P(A)$. The rank bound holds also when $P$ fixes $A$, and the transvection assertion then holds vacuously. In particular every nonidentity member of $Z(U)$ or $U'$ has centralizer in $H$. Such members are fixed by a common plane of $P$ since the odd action of $C_P(A)$ on $Z(U)$ is trivial by the power layers.

For two distinct labels $H_i,H_j$ conjugate to $H$ and with transported $U_i,U_j$, this gives
$$
 \begin{gathered}
     Z(U_i)\cap Z(U_j)=1,\qquad Z(U_i)\cap U_j'=1,\qquad
                          U_i'\cap U_j'=1,\\
                     U_i\cap U_j\text{ abelian}.                     \tag{3}
 \end{gathered}
$$
Every nonidentity member of a displayed intersection would have centralizer containing a three and lying in $H_i\cap H_j$. The last conclusion uses only the intersection of the two derived subgroups.

## 3. The escaping module

We have $N_G(Z)\le H$ by local containment. Choose an escaping $X$ using Primitive, §4 and write
$$
        R=O_2(X),\quad M=X\cap H,\quad E=\langle Z^X\rangle.
$$
Then $E\le\Omega_1 Z(R)$, $C_T(E)=R$, $3\nmid|C_G(E)|$, and [Gap](Gap.md) applies with its pointwise hypothesis. In fact $E\le U$.

For this last assertion suppose $e\in E\setminus U$. If $\pi(e)$ acts nontrivially on $\bar P$, the first argument of [PlaneKernel, §1](PlaneKernel.md) supplies an offender with displacement one on $E$, so $X/R=S_3$ on a natural plane. This argument involved only the simultaneous sign lift in $P$ and the module $A$. Thus $e$ acts by a transvection on $A$ moving $\bar P$, excluded by §2.

Otherwise choose an order-three sign vector $a$ inverted by $\pi(e)$ as in [Crossing, §2](Crossing.md). The inversion and the trivial action of $\pi(e)$ on $\bar P$ imply that $a$ centralizes $A$ and hence $Z(U)$. Apply (2) with $B=\langle a\rangle$ to obtain the commuting product $U=F_B C_B$, with $Z(F_B)\le Z(U)$ and $F_B$ of class at most two. Thus $F_B/Z(F_B)$ is abelian and has no nonzero fixed point for $a$. Its action by $T$ factors through $\Sigma$ since $[U,F_B]\le Z(F_B)$. These are precisely the structural inputs for [ClassTwo, §6](ClassTwo.md). In particular $[F_B,e]\le E$ makes the entire quotient elementary by the sum of its displacement space and the $a$-translate. The hyperplane and small-rank arguments there now apply, excluding the crossing without any assumption on the class of $C_B$.

## 4. Strict displacement

Suppose the strict alternative of Gap holds. Put
$$
      W=A\langle E^P\rangle,\qquad D=C_U(W),\qquad
               R_0=R\cap U,\qquad F=[U,P],\qquad V_1=F/C_F(W).
$$
The abelianness comparison of [Strict, §1](Strict.md) makes $W$ elementary with $W\le D\le R_0$. Indeed $E,E^p$ are normal in $U$ and elementary themselves, so this comparison uses only strictness on elementary subgroups. Now $W,D$ are normalized by $U P T_1$, and $V_1$ is a binary module through $P\rtimes\Sigma$. In fact $[F,W]\le F'\cap W\le A$ by (2), so the operator on $W$ of each member of $F$ has order at most two. We do not claim that the whole quotient $U/D$ is elementary.

We have
$$
                          C_P(V_1)\cap C_P(A)=1 .                    \tag{4}
$$
If $p$ lies in this intersection it centralizes $U/D$ since $U=F C_U(P)$. For $w\in W$, $u\in U$,
$$
                  [w^p,u]=[w,u^{p^{-1}}]^p=[w,u].
$$
Indeed $p$ fixes $U'$ and $u^{p^{-1}}$ differs from $u$ by an element centralizing $W$. Thus $w^p w^{-1}$ centralizes $U$ (use the equivalent commutator with $u$ in the first position, or the equality of the two conjugations by $w$ and $w^p$). It lies in $A$, so is fixed by $p$. Odd order gives $w^p=w$, and $C_G(E)$ is prime to three. This proves (4). The kernel on $V_1$ has rank at most one since it commutes with the kernel on $A$ of rank at least two.

Use the other label kernels $R_j$ as in PlaneKernel, §3, and write
$$
 \begin{gathered}
    B=R_0\cap R_j,\quad S=\pi(R_j),\quad h=r_2(S),\quad
    I=C_S(P/C_P(V_1)),\quad g=r_2(I),\\
    k=\log_2|R_0:D|,\quad e=\log_2|W:W\cap B|,\quad
    b=\log_2|A:A\cap B|,\quad l=\log_2|B:C_B(W)|.
 \end{gathered}
$$
By (3) the group $B$ is abelian, and $|R_0:B|=2^h$ by the equal orders of the label kernels. Since $W\le R_0$ we have $e\le h\le3$. The group $A(W\cap B)$ lies in $C_W(B)$, giving
$$
                             d_W(B)\le e-b\le3.
$$
If $l>0$, we have the **strict** lower bound $d_W(B)>l$. To see it, start with $B$ and pass at each step to the kernel on one more $E^p$ with nontrivial current image. Such a space exists until the current subgroup centralizes $W$. At a step with group $B_0$ its image on $E^p$ is abelian with fixed codimension at most three since $E^p\le W$. Every elementary subgroup of that image has strict displacement by the transported hypothesis on $E$, using $C_{T^p}(E^p)=R^p$ and $B_0\le U\le T^p$. By (1) the increase of the fixed space on $E^p$ is strictly larger than the logarithmic kernel drop. This increase is a lower bound for the increase on $W$ since the fixed spaces on $E^p$ are the intersections with it. Summing proves the claim.

On the other side $g\le1$ and $I$ acts faithfully on $\bar P$ by (4) and the sign axis argument of PlaneKernel, §3. The rank estimate of Strict, §2 gives $k\ge\dim[V_1,S]\ge h-g$ by $[F,R_j]\le F\cap R_0$. Also $[A\cap B,R_j]\le A\cap U_j'=1$ by (3), so $b\ge d_A(S)\ge g$. Consequently
$$
             h-g\le k\le h-e+l\le h-b\le h-g,
$$
where the second inequality counts $BW\le R_0$ modulo $D$. Thus $l=0$, $e=b=g$, $k=h-g$, and $D=AB$. If $g=1$ the nontrivial operator of $I$ is a transvection acting nontrivially on $\bar P$, contrary to §2. Therefore $g=0$ and $D=B$ at every other label. Their common intersection $D$ is normal in $X$ and normalized by $P$, impossible by local containment.

## 5. The natural alternative

We are left with $X/R=\operatorname{SL}_2(q)$ on $E$, $q=2^n$ with $n$ odd, $T=RU$ and $E\le U$. Indeed the image of $U$ in the translations is all or nothing by the point stabilizer. In the latter case $E\le A$ would contradict $3\nmid |C_G(E)|$. Use the labels with $R_i=C_{U_i}(E)$ and $R/R_i=\Sigma$. A nonzero $v\in E\setminus Z_i$ has trivial stabilizer in $P_i$ by the centralizer containment at $Z_i^\#$ and strong embedding.

When $q\ge8$ the augmentation argument of [ClassTwo, §3](ClassTwo.md) gives $R_i$ abelian by (3). If $E^p\le R_i$ at the original label for every $p\in P$, then $R_i=C_U(E^p)$ and $P$ normalizes $R_i$, so $[U,P]\le R_i$ by $[P,T_1]=P$ and the trivial $T$-action on $U/R_i$. This contradicts Lifts, §3. Otherwise the reciprocal natural actions give
$$
                  Z=[E,E^p]=Z^p,\qquad U=EE^p Z(U)
$$
as in PlaneKernel, §4. These equalities require only $R_i$ abelian. The second equality expresses $U$ as a product of two mutually normalizing abelian subgroups and its centre. Hence $U$ has class at most two, excluded by TorusStrict, §5.

Suppose $q=2$ and $[A,P]\ne1$. The proof of PlaneKernel, §5 applies with two checks. First $\dim A\ge4$ since a three-dimensional action with one fixed line and one rotating plane would admit a transvection moving $\bar P$, excluded by §2. Second we justify the rank-one commutator maps there without class two. For $i\ne j$ take $L=A_j\cap R_i$. The disjoint normal groups $A_i,A_j$ in $R$ commute by (3), so $\dim L\ge\dim A_i-(s-1)\ge2$. At the original label $i$, any $a\in L$ centralizes $R_i$ since $[a,R_i]\le A_j\cap U'=1$. Thus $a$ is an involution in $Z(R_i)$, or the identity. As $R_i$ has index two in $U$, the product $aa^u$ for $u\in U\setminus R_i$ lies in $Z(R_i)$ and is fixed by $u$, since $u^2\in R_i$. It follows that
$$
                [a,u]=\xi(u)c(a)\quad (u\in U),\qquad c(a)\in A,
$$
with $\xi$ the quotient by $R_i$ and $c$ linear injective. This is (8) of PlaneKernel. Its translates by the plane in $C_P(A)$ still take values in $A$. The repeated output argument through (10) there uses only these central maps, abelianness of $R_i\cap R_j$, and the trivial stabilizer on $E\setminus Z_i$. It forces index sixteen, hence $R=R_iR_j$, putting $L$ in the line $Z_j$ contrary to its dimension.

## 6. Three labels with fixed $A$

Now $P$ fixes $A$ and hence $Z(U)$. Use $F=[U,P]$ and $C=C_U(P)$ with $U=FC$ and $[F,C]=1$. Replace the space $U/Z(U)$ of ClassTwo, §1 by
$$
             V_2=F/Z(F),\qquad \rho:U\longrightarrow V_2,\quad
                                fc\longmapsto f Z(F).
$$
This is a well-defined epimorphism by commutation and $F\cap C\le Z(F)$. Its commutator pairing is calculated on $F$ against all of $U$, since the $C$ factor commutes with $F$. The action of $P$ on $V_2$ is faithful since it fixes $Z(F)\le Z(U)$ and $C$. Also $V_2$ has exponent at least four. Otherwise every square in $F$ is fixed by $P$, hence every square in $U=FC$ is fixed as well, contradicting [Frattini](Frattini.md).

Apply ClassTwo, §1 to the class-two group $F$ with any elementary triple of $P$. Every abelian subgroup of $F$ has index at least sixteen. But $B=R_i\cap R_j$ is abelian of index at most sixteen in $U$. Applying this to $F\cap B$ forces equality in both indices, $R=R_iR_j$, and exactly three nonzero summands in $V_2$ of exponents $4,2,2$ for the chosen triple. As in ClassTwo, §4, $A_i\cap\bigcap_l R_l=Z_i$ by (3) and $R=R_iR_j$.

For the nonzero member $v$ of the other line $Z_j$ the vector $\rho(v)$ cannot lie in the exponent-four summand. In fact the plane killing that summand would fix the $F$ component modulo $Z(F)$, so fix it by oddness since it fixes $Z(F)$. It fixes the $C$ component as well, impossible. Hence $\rho(v)\notin 2V_2$. The commutator map against $v$ on $F$ has image $Z_i$ by nonzero pairing with $\rho(v)$ and the natural action. Choose two vectors of the exponent-four summand with commutator of order four and adjust by a common vector in the two lower summands as in ClassTwo, §4 to make both perpendicular to $\rho(v)$. Their lifts in $F$ centralize $v$ and hence belong to $R_i$. Their commutator $c$ of order four lies in $Z(F)\cap R'$. Its square belongs to $A_i\cap\bigcap_l R_l=Z_i$. Transporting to label $j$ gives a square root of $v$ in $R'\le U$. Applying the homomorphism $\rho$ gives $\rho(v)\in 2V_2$, the final contradiction.

### Scope checks

* A fixed derived subgroup does not imply a fixed Frattini subgroup. The exponent-four summand in the last argument is needed precisely because those conditions can differ.
* In §4 applying a rank inequality directly to the order of an arbitrary abelian subgroup would be unjustified. The small bound of three comes from the two label kernels and is used before the Jordan calculation. No bound on the class of the centralizing factor $C_U(P)$ is required.
* All input results used above precede this argument. In particular the class-two corollary of TorusStrict is used once after obtaining the commuting-product description in the natural case.
