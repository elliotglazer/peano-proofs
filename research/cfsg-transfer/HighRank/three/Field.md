# Crossing and the size of the natural field when the centre moves

Keep the hypotheses of [Active](Active.md), including $[P,\Phi(U)]=1$, and the escaping $X$ and its module $E=\langle Z^X\rangle$ of §3 there.

**Reduction.** The only possibility is
$$
 \begin{gathered}
    E\le U,\qquad X/R=S_3,\qquad M=T,\qquad T=RU,\\
          E=N\oplus C_E(X),\qquad N\text{ a natural binary plane},\\
         Z=C_E(T),\qquad \langle z\rangle=[E,U]=Z\cap\Phi(U),
                          \qquad |z|=2 .                            \tag{1}
 \end{gathered}
$$
The equality $C_E(X)=1$ is **not** assumed. In particular the passage to the natural action in this argument is on a quotient first.

## 1. Crossing through the central involutions of $U$

Suppose $E\not\le U$. Choose $e\in E\setminus U$ and an order-three sign vector $a$ inverted by $\pi(e)$ as in [Crossing, §2](Crossing.md). The map $E\to\Sigma$ has an $M$-fixed coordinate moved by $X$ exactly as there, since $Z\le U$ generates $E$ under $X$.

If $a$ centralizes $A$, the full argument of Crossing, §§2–4 applies to $[U,a]$. To verify the only change, [Active, §1](Active.md) gives its centre elementary and contained in $A$. Since $a$ fixes that centre, this is exactly the derived subgroup, as in Interlock, §1. The rest of that calculation uses (4) of Active, the $M$-fixed coordinate just obtained, the one negative sign, and the primitive tests [Hyperplane](Hyperplane.md) and Crossing, §1, none of which require the other elements of $P$ to fix $A$. This gives a contradiction.

Otherwise take $D=[A,a]\ne1$. Its nontrivial $a$-weights are interchanged by $e$, so $D_0=[D,e]=C_D(e)$ is half-dimensional and $D=D_0\oplus D_0^a$. As $[D,e]\le E$, the sign kernel in $E$ for $a$ fixes $D_0$ elementwise. It commutes with $a$ on $A$, so fixes $D_0^a$ too. Thus $d_E(D)=1$, and $DR/R$ is a nonzero elementary subgroup. In particular it is an offender, meaning its fixed-space codimension on $E$ does not exceed its rank.

If $E\le U$, [Equality](Equality.md) excludes the absence of an offender. Hence in all cases there is an offender. Use [Primitive, §§1–3](Primitive.md) with (4) of Active. The intersection of two opposite point stabilizers, or the core in the solvable case, gives exactly as in [Natural, §3](Natural.md)
$$
        X/R=\operatorname{SL}_2(2^n),\qquad n\text{ odd},\qquad
        M=N_X(T),\qquad W=T/R\text{ the translations}.
$$
In particular the cyclic rotation case reduces to $S_3$. These steps require only strong embedding and the kernel condition. For $n>1$ the only offender is $W$ itself by Primitive, and for $n=1$ this is immediate. In both cases $d_E(W)=n$.

Put $C=C_E(X)$. For $n>1$ the module $E/C$ is the natural binary module over the field of size $q=2^n$, by the translation-offender conclusion of Primitive. At $n=1$ split off the fixed space of the rotations by averaging. Its complement is a single natural binary plane since a reflection has displacement one and interchanges the two opposite nontrivial weights. The projection of $Z$ on the summand fixed by rotations is fixed also by the reflection and thus by $X$. Since the $X$-translates of $Z$ generate $E$, this summand is exactly $C$. Thus also at $n=1$ the quotient is natural. We have
$$
                 Z=C_E(W),\qquad C\cap\Phi(U)=1 ,                    \tag{2}
$$
the second assertion by $C_G(v)\le H$ for every nontrivial $v\in\Phi(U)$ and $X\not\le H$. It follows from $|E:Z|=q$ that $Z/C$ is the entire translation-fixed line. If $E\not\le U$ then $d_E(D)=1$ from above forces $n=1$, since every nontrivial translation costs at least $n$ on $E/C$.

## 2. The translation subgroup is covered by $U$

We have $T=RU$. Indeed $U=T\cap K$ is preserved by $M=N_X(T)$ and the nonzero translations form one orbit under $M$. If $U\le R$, choose any $x\in X\setminus M$. Then $U$ and $U_1=U^x$ both lie in $R$ and are normal there. One can repeat the proof of [Active, §2](Active.md), from (3) to the end of that section. Here are the exact checks. We have $U_1\le T$, $H^x\ne H$, $J=U\cap U_1$ elementary, and $h=\log_2|U:J|=r_2(\pi(U_1))>0$ by $N_G(U)\le H$. Thus [Code, §4](Code.md) and the quaternion-plane bound there used in Active apply. The sole extra condition used in that proof for $f=2$ was $[F,U_1]\le F\cap J$. This holds since $F$ is normal in $T$ and $U,U_1$ are normal in $R$. This gives the same contradiction.

## 3. Excluding a crossing at field size two

Suppose $E\not\le U$, so $q=2$, $E\cap U=Z$. Put $s=\pi(e)$ for the element of §1 and let $z$ generate $[E,T]$ of order two. The action of $e$ on $A$ is a transvection with displacement line $\langle z\rangle$ since $D$ is moved and $[E,T]$ has order two. This action is the action of $s$. The zero fixed space of $a$ on $D$ implies $z$ is not fixed by $P$.

We show the stabilizer of $z$ in $P$ has index at most three. On $A$, the $P$-conjugates of this transvection have pairwise products in the odd image of $P$. There are at most three distinct conjugates. Indeed write a transvection as $1+v_i f_i$ with $f_i(v_i)=0$. For different members, $f_i(v_j)=f_j(v_i)=1$, since otherwise the product is unipotent and of odd order. The conjugate of the first by the second is a transvection with vector $v_1+v_2$ and functional $f_1+f_2$. Its product with any third member still lies in the image of $P$ since all transvections used represent the same coset of that image. But $(f_1+f_2)(v_3)=0$, so the third must be precisely this conjugate. This proves the bound. The stabilizer of the transvection fixes its displacement and thus $z$. In particular a plane of $P$ fixes $z$, by intersecting an elementary triple with the stabilizer.

As $1\ne Z\cap\Phi(U)$ by Active, take $1\ne v$ in this intersection. It is fixed by all of $P$. Now $Z=\langle z\rangle\oplus C$ and $v\notin C$ by (2). Hence $vz\in C$ is nonidentity since $z$ is moved by $P$. It is fixed by the plane just obtained, so local containment puts $C_G(vz)\le H$, contrary to $X$ centralizing it. This proves $E\le U$.

## 4. The larger fields

Every nonzero translation from $U$ has displacement on $E$ mapping onto the translation-fixed line in $E/C$. Its displacement lies in $Z\cap\Phi(U)$ by $E\le U$ and trivial action on $E/Z$. By (2) all these displacements are the very same subgroup
$$
                     Z_0=[E,U]=Z\cap\Phi(U),\qquad |Z_0|=q .
$$
Every nonzero translation has fixed group exactly $Z$ on $E$, and $P$ fixes $Z_0$, even though $Z$ itself can move.

Suppose $q\ge8$. Write $R_i=U_i\cap R$ at the projective labels. These groups are elementary by [Interlock, §3](Interlock.md). That proof uses the $\Sigma$-valued permutation module, $T=RU$, the $q+1\ge9$ labels, and (2) of Active, all available here. We have $R_i=C_{U_i}(E)$. At the original label if every $E^p$ for $p\in P$ lies in $R_i$, then $R_i$ centralizes each, so $R_i=C_U(E^p)$ and $P$ normalizes $R_i$. Since $T$ acts trivially on $U/R_i$ and $[P,\Sigma]=P$, we would have $[U,P]\le R_i$, abelian, contrary to Lifts.

Otherwise take $B=E^p$ moving $E$. Then $B\cap R_i=Z^p$ since $E$ in turn acts nontrivially on $B$ by the transported translation rule. Thus $B$ covers $U/R_i$ and $E$ covers $U/R_i^p$. Both $R_i$ and $R_i^p$ are elementary and their product is $U$. Their intersection is therefore $Z(U)$, and
$$
                 R_i=E Z(U),\qquad R_i^p=B Z(U) .
$$
On $U/Z(U)$ the two images of $E,B$ are complementary totally singular spaces for squaring. The sum of any nonzero vector from each has nonzero square in $Z_0$ since nonzero translations have fixed space exactly $Z$. These statements use $Z^p$ in the second factor and do not need $Z=Z^p$. The group $T$ fixes the first space pointwise by $[E,T]\le Z$, and acts trivially on the quotient by it. Adding a nonzero first coordinate to a nonzero vector in the second space would destroy singularity, so $T$ fixes that space pointwise too. Hence $P=[P,\Sigma]$ acts trivially on $U/Z(U)$, again making $[U,P]$ abelian. This excludes $q\ge8$ and proves (1).
