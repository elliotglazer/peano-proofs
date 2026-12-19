# The case when a plane at three centralizes $A$

Use the strong class-two hypotheses of [KernelLine](KernelLine.md), hence also [ClassTwo](ClassTwo.md) and the fixed involution $z$ of $P,T$. Here assume
$$
                        r_3(C_P(A))\ge2,\qquad A=\Omega_1 Z(U).
                                                                    \tag{1}
$$
All nonzero members of $A$ then have their centralizers in $H$. In fact every nontrivial subgroup of $Z(U)$ has normalizer in $H$, since $C_P(A)$ fixes $Z(U)$ pointwise by coprime action. We retain the conclusion $[A,P]\ne1$ of ClassTwo.

**First result.** For each escaping $X$ over $T$ supplied by Primitive, the module $E=\langle Z^X\rangle$ gives the natural alternative of [Gap](Gap.md). The proof controls the case of strict displacement even when $\Phi(U)$ and $A$ both move.

## 1. The module stays in $U$

Write $R=O_2(X)$, $M=H\cap X$ and $Z=\Omega_1 Z(T)$. The required $X$ exists as $N_G(Z)\le H$. As in ClassTwo, §2, $E\le\Omega_1 Z(R)$, $C_T(E)=R$ and $C_G(E)$ is prime to three. For $x\notin H$,
$$
                  Z(U)\cap Z(U^x)=1,\qquad U\cap U^x\text{ abelian}. \tag{2}
$$
Indeed every nonidentity central element in either group has centralizer contained in the respective local, and that centralizer contains a plane at three. Use strong embedding and class two.

We first prove $E\le U$. Suppose $e\in E\setminus U$ acts nontrivially on $\bar P=P/C_P(A)$ through $\Sigma$. Choose a simultaneous sign vector in $P/\Phi(P)$ negative at $\pi(e)$ surviving on the top of $\bar P$, using the Frattini action test. For the kernel of its sign lift to a fixed element of $P$ by coprime fixed-point lifting. In the subgroup fixed by that kernel take its difference under $\pi(e)$. This yields $a\in P$ whose top is the given vector multiplied by $-2$, inverted by $\pi(e)$ and fixed by the sign kernel. Here $a$ can have arbitrary 3-power order.

The space $D=[A,a]$ is nonzero and $D_0=[D,e]=C_D(e)$ has half its dimension since $e$ interchanges opposite nontrivial weights of $a$. Moreover $D=D_0\oplus D_0^a$ since no nontrivial odd-order eigenvalue equals its inverse.

Every element of $E$ positive on $a$ fixes $D_0\le E$ and commutes with the action of $a$ on $A$, so fixes $D$ pointwise. Thus $DR/R$ is an offender on $E$ with displacement one. By Primitive and Gap it must be the full translations in the natural case, and $q=2$ since the displacement of the translations is $\log_2 q$. In particular $[E,T]$ has order two. Since $[A,e]\le[E,T]$ and $e$ acts nontrivially on $D$, this gives a transvection of $A$ by the involution $e$, contrary to [KernelLine, §5](KernelLine.md).

Otherwise $\pi(e)$ centralizes $\bar P$. Choose an order-three sign vector $a\in P$ inverted by $\pi(e)$ as in [Crossing, §2](Crossing.md). This $a$ centralizes $A$ by its inversion and thus fixes $Z(U)$ pointwise. The argument of [ClassTwo, §6](ClassTwo.md) applies unchanged. Only $a$ was needed to centralize the centre in its proof. The kernel condition for $E$ and the coordinate moved by $X$ hold by (1) and $E\not\le U$. This too is impossible, proving $E\le U$.

## 2. Strict displacement and the common kernel on two modules

Assume now the strict alternative of Gap, with displacement at least $5/4$ times rank on every elementary subgroup of $T/R$. Then
$$
          W=A\langle E^P\rangle\text{ is elementary},\qquad
          W\le D=C_U(W)\le R_0=U\cap R .
$$
Indeed the opposite comparisons on $E,E^p$ of [Strict, §1](Strict.md) give pairwise commutation, and $A$ is central in $U$. The subgroups $D,W$ are normalized by $UPT_1$. Set
$$
                     V_1=U/D,\qquad P_1=P/C_P(V_1).
$$
Because $[U,W]\le A$, the quotient $V_1$ is binary with its action of $P\rtimes\Sigma$. Moreover
$$
                     C_P(V_1)\cap C_P(A)=1.                          \tag{3}
$$
In fact a member of this intersection centralizes $W$ by the commutator proof of ClassTwo, §5, using its pointwise trivial action on $A$. But $C_G(E)$ is prime to three. Since both kernels in (3) are normal, they commute. By (1) and the rank-three bound, $r_3(C_P(V_1))\le1$. In particular this latter kernel is cyclic if nontrivial.

## 3. Comparing the two labels

As in Strict transport $R_0$ to each label of $X$ on the cosets of $M$. The coordinate maps on $R$ are well defined by transport of $R\to\Sigma$, since $M\le H$ preserves projection to this abelian quotient. Write $R_j=R\cap U_j$ for another kernel. Here $U_j$ may be chosen by any fixed transporter. Let
$$
 \begin{gathered}
     B=R_0\cap R_j,\qquad S=\pi(R_j),\qquad h=r_2(S),\qquad
                       I=C_S(P_1),\quad g=r_2(I),\\
     k=\log_2|R_0:D|,\quad e=\log_2|W:W\cap B|,\quad
     b=\log_2|A:A\cap B|,\quad l=\log_2|B:C_B(W)|.
 \end{gathered}
$$
The two kernels have equal order, so $|R_0:B|=2^h$. Here $g\le1$. Indeed the order-three layer of an $I$-invariant self-centralizing abelian normal subgroup of $P$ has $g$ independent sign axes for $I$ by [Elementary, §1](Elementary.md). Their span lies in $[P,I]\le C_P(V_1)$ by inversion. By (3) the action of $I$ on $\bar P$ is faithful, since its commutators with $P$ cannot lie in both kernels.

The group $B$ is abelian by (2). We have
$$
 \begin{aligned}
                5l/4&\le d_W(B)\le e-b,\\
                    k&\le h-e+l\le h-b-(e-b)/5 .                   \tag{4}
 \end{aligned}
$$
For the lower bound descend to successive kernels on the $E^p$ as in Strict. Each image is elementary since the whole action of $U$ on $W$ factors through $V_1$. A nontrivial kernel drop always occurs on one of these spaces since $B$ fixes $A$. For the upper bound the whole subgroup $A(W\cap B)$ centralizes $B$. Its index in $W$ is $2^{e-b}$. The order comparison with $BW\le R_0$ gives the second line.

On the other hand
$$
                  k\ge\dim[V_1,S]\ge h-g,\qquad
                  b\ge d_A(S)\ge g .                               \tag{5}
$$
Indeed $[U,R_j]\le R_0$ by normality in $T$, and a complement to $I$ in $S$ acts faithfully on $P_1$, so use Strict, §2 on $V_1$. Also $[A\cap B,R_j]\le A\cap U_j'=1$ by (2) and normality of $A$ in $T$. Finally $I$ acts faithfully on $\bar P$, so its displacement on $A$ is at least $g$ (here $g\le1$).

Thus equality holds throughout. We obtain
$$
              e=b=g,\qquad l=0,\qquad k=h-g,\qquad D=AB .
                                                                    \tag{6}
$$
Indeed $AB$ lies in $D$ with exactly the required order. In particular $D$ is abelian. If $g=1$, take $t\in R_j$ projecting to the nontrivial element of $I$. Then $d_A(t)=1$ by (5)–(6), and its transvection does not centralize $\bar P$. The subgroup $F=[P,\pi(t)]\le C_P(V_1)$ moves the displacement line. To see this, in the image on $A$ it contains the products of the transvection with its $P$-conjugates, and at least one of these products cyclically permutes the three lines of the plane in KernelLine, §3. Now
$$
               [V,F]\le D,\qquad t^2\in B\le D,\qquad
                             V=\Omega_1 Z(Q),
$$
since $V\le U$, $F$ centralizes $U/D$ and $R/R_0$ is elementary. Thus $[V,F,t^2]=1$ by abelianness of $D$, contrary to [KernelLine, §7](KernelLine.md).

It follows that $g=0$ for **each** other label. By (6), $D=R_0\cap R_j$ for each, so $D$ is their common intersection and is normal in $X$. But $P$ normalizes $D\ge W\ne1$. Local containment implies $X\le N_G(D)\le H$, impossible. This proves the first result.

## 4. The natural case at $q\ge8$

**Theorem.** The hypothesis (1) is impossible. Thus in class two the kernel $C_P(A)$ has rank at most one.

By §§1–3, $X/R=\operatorname{SL}_2(q)$ at $q=2^n$ with $n$ odd, $M=N_X(T)$, and $E\le U$ is natural. We have $T=RU$. Indeed the image of $U$ in the translations is invariant under the point stabilizer, and if trivial we would have $E\le A$ by $C_G(U)\le U$. The plane in (1) would then centralize $E$, contrary to the $3'$-centralizer. Thus $R_i=C_{U_i}(E)$ has index $q$ in $U_i$ and $R/R_i=\Sigma$. Distinct labels now have well-defined $U_i,A_i,Z_i$ since the point stabilizer preserves them. Also $A_i\le R_i$ since $E\le U_i$. Any nonidentity $v\in E\setminus Z_i$ has trivial stabilizer in $P_i$ by transporting it into $Z_i^\#$ and using strong embedding.

At $q\ge8$ apply exactly the first paragraph of [ClassTwo, §3](ClassTwo.md), which used (2) and the augmentation decomposition, to get $R_i$ abelian. Drop the subscript at this label, except in $R_i$. If $E^p\le R_i$ for every $p\in P$, then $R_i$ centralizes $E^p$ and hence equals $C_U(E^p)=R_i^p$. The trivial action of $T$ on $U/R_i$ and $[P,T_1]=P$ imply $[U,P]\le R_i$ abelian, contradicting [Lifts, §3](Lifts.md). Indeed at least two top signs exist, and the nonabelian commutator subgroup supplied there lies in $[U,P]$.

Otherwise $E^p$ acts nontrivially on $E$ for some $p$. We did not assume $Z^p=Z$, but
$$
                            Z=[E,E^p]=Z^p
$$
by the two natural actions. On either natural space a nonidentity translation has displacement equal to the entire fixed line. Therefore as in ClassTwo, §3 the two groups cover each other's translations, and
$$
                    U=E E^p Z(U),\qquad U'=Z .
$$
Let $J=\bigcap_j R_j$. Since $Z\le E\le J$, the translations from $U$ act trivially on $R_i/J$. This forces $R_i=J$. Indeed if the augmentation part of the image of $R$ on the labels is nonzero, it contains a function supported on two distinct labels different from $i$, with the same nonzero value on the two. This belongs to the image of $R_i$ and is moved by some translation since $q>2$. If there is no augmentation part, all functions are constant and the kernel at one point is the common kernel. This proves the assertion.

Now $J=R_i$ is independent of $i$, and $J^2\le Z(U_i)$ for every $i$ by class two and exponent two of $U_i'$. By (2), $J^2=1$. Since $U=R_i E^p$, both factors elementary, $\Phi(U)=U'=Z$. The group $P$ preserves this characteristic subgroup and $T$ fixes it, so $[P,T_1]=P$ fixes it too. This contradicts [Frattini](Frattini.md). The argument allows $P$ to move other members of $A$.

## 5. Three labels and repeated commutator maps

Suppose $q=2$ and write $i,j,k$ for the three labels. We have
$$
         A_i\cap A_j=1,\qquad [A_i,A_j]=1\quad(i\ne j).
$$
The first assertion follows by (2). For the second, both groups lie in $R$ and are normal there, since $R\le T_i\cap T_j$. We have $\dim A_i\ge4$. Indeed $A_i$ contains the nonzero fixed vector $z_i$ of $P_i,T_i$ from ClassTwo, §7, and has a nontrivial moving part under $P_i$. This moving part has dimension at least two. In dimension three for $A_i$ it would be a binary plane, and the fixed line would be pointwise fixed by $T_i$ as well. Some involution of $T_i$ acts nontrivially on the image of $P_i$ on this plane, by the top sign and [Lifts, §1](Lifts.md). It therefore acts as a transvection on $A_i$, excluded by [KernelLine, §5](KernelLine.md).

Return to label $i$ and use $U,A,P$ there. Set
$$
                     B=R_i\cap R_j,\qquad L=A_j\cap R_i .
$$
Since $A_j$ centralizes $A$, its image under $\pi_i$ lies in the kernel of the action of $\Sigma$ on $A$. This is a proper subgroup by the nontrivial action on $P/C_P(A)$ and the absence of a trivial top sign. Thus
$$
                      m=\dim L\ge \dim A-(s-1)\ge2 .                \tag{7}
$$
In particular $L$ contains the line $Z_j$ of $E$. We use a subgroup $D\le C_P(A)$ which is an elementary plane, and write $\xi:U\to\mathbf F_2$ for the quotient with kernel $R_i$.

For $a\in L$, $[a,R_i]\le A_j\cap U'=1$ by $R_i\le R$, normality of $A_j$ in $R$, and (2). As $U$ has class two, its commutators with $a$ have order at most two. We obtain the formula
$$
                      [a,u]=\xi(u)c(a),\qquad c(a)\in A,             \tag{8}
$$
in additive notation for the centre. The map $c$ is linear and injective, since a member in its kernel belongs to $A\cap A_j$. Take a basis $a_1,\ldots,a_m$ of $L$, with $a_1$ the nonidentity member of $Z_j$. Put
$$
       W=\langle L^D\rangle,\qquad K_0=C_U(W),\qquad V_0=U/K_0 .
$$
The translates of $a_b$ for a fixed $b$ have commutator maps with the **same** output vector $c(a_b)$ since $D$ fixes $A$. The functionals on the inputs are precisely the $D$-translates of $\xi$.

It follows that $V_0$ is binary and $V_0^*$ is the span of these functionals. Indeed $K_0$ is the intersection of their kernels and the span is the full annihilator of this intersection. The action of $D$ on $V_0$ is faithful. If $d\in D$ is in its kernel then it fixes each commutator map, in particular the one for $a_1$. Hence $a_1^d a_1^{-1}\in Z(U)$, fixed by $d$ as $D$ fixes $A$. Odd order forces $a_1^d=a_1$. But $a_1\in E\setminus Z_i$ has trivial stabilizer in $P$. Therefore
$$
                  n_0=\dim V_0\ge4                                  \tag{9}
$$
by two independent nonzero opposite pairs for the plane $D$.

The commutator map on $W$ has kernel $W\cap Z(U)$ and image precisely the direct sum of $m$ copies of $V_0^*$, with output lines $c(a_b)$. Indeed the displayed translates generate each copy and the output vectors are independent by (8). Also $W$ is abelian. For different $b,b'$ every translate of $a_b$ commutes with every translate of $a_{b'}$ since their commutator belongs to the intersection of two distinct output lines. This shows that each such generator belongs to $K_0$, since there is another index and the functionals for that index already span $V_0^*$. Hence $W\le K_0$ as asserted.

The group $B$ is abelian by (2) and has index at most sixteen in $U$ since $|U:R_i|=2$ and $|R:R_j|\le8$. Write $l=\log_2|B:B\cap K_0|$. Commuting with $B$ requires each of the $m$ independent functionals to vanish on the $l$-space $B K_0/K_0$. Thus
$$
          \log_2|W:W\cap B|\ \ge\ \log_2|W:C_W(B)|=ml.
$$
As $W\le K_0$, taking indices through $B K_0$ gives
$$
           4\ \ge\ \log_2|U:B|
                \ \ge\ n_0-l+ml
                \ =\ n_0+(m-1)l\ \ge\ 4 .                          \tag{10}
$$
Indeed $K_0\triangleleft U$ by (8), and $|B K_0:B|=|K_0:B\cap K_0|\ge|W:W\cap B|$.

Consequently $|U:B|=16$ and $R_iR_j=R$, since $|R_i:B|=8=|R:R_j|$. But $L$ centralizes $R_i$ as above and centralizes $R_j$ since $L\le A_j$. Thus $L\le\Omega_1 Z(R)=E$, the equality following as in ClassTwo, §4 from $|T:R|=2$ and $|Z|=2$. Hence $L\le A_j\cap E=Z_j$, contrary to (7). This proves the theorem.

### Scope checks

* In (4), adjoining $A$ to $W$ and retaining $b$ in the upper bound are necessary when the image on $V_1$ alone is not faithful on $P$. The final element $t$ used with KernelLine, §7 is not assumed to be an involution.
* The action of $P$ on $Z$ need not be defined until the equality $Z=U'$ in §4. Before this, the single distinguished fixed involution suffices.
* At three labels, linear independence in (10) refers to the $m$ output lines of commutator forms and all their common input functionals. No assumption about distinct $D$-module constituents of $U/\Phi(U)$ is required.
