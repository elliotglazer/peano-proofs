
# B3.7 · Recognition from a generalized dihedral centralizer

**Theorem.** Let $G$ be a nonabelian simple finite group with one class of involutions. Suppose $t$ is an involution and
\[
   H=C_G(t)=T\rtimes\langle s\rangle
\]
where $s$ is an involution acting by inversion on an abelian group $T$ of even order $M$ with unique involution $t$. Suppose distinct conjugates of $T$ intersect trivially. If $M\ge4$, then for one $\delta\in\{1,-1\}$, $q=2M+\delta$ is an odd prime power and
\[
                         G\simeq\operatorname{PSL}_2(q).
\]
If $M=2$ the normalizer of $H$ is strongly embedded.

This supplies the Brauer–Suzuki–Wall step used in the dihedral branch. Compare the [source assembly](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/GorensteinWalter/BrauerSuzukiWall.lean), its [structural argument](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/GorensteinWalter/BrauerSuzukiWallStructure.lean) and [permutation group endpoint](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/GorensteinWalter/BrauerSuzukiWallZassenhaus.lean). Here a single character calculation gives the order including $M=4$, and the last step determines the action on the projective line directly. We use the finite arithmetic, transfer and ordinary character framework of [v2 §§2, 4 and 27](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). No recognition theorem or odd-order solvability hypothesis is used.

## 1. The torus and its character differences

Write $D=t^G$ and $r=|D|=[G:H]$. The normalizer of $T$ equals $H$ because $t$ is characteristic in $T$. Thus $\lvert G\rvert=2Mr$ and $T$ has $r$ conjugates. Call the elements of their union other than 1 the **torus elements**. They include every involution. Every nonidentity element of $H$ is a torus element since those outside $T$ are involutions. If $x\in T\setminus\{1\}$ then anyone centralizing or inverting $x$ normalizes $T$ by the intersection hypothesis. Thus $C_G(x)=T$ when $x\ne t$. For any $x\in T\setminus\{1\}$ the number of ordered pairs of involutions with product $x$ equals $M$. Indeed, the first factor must invert $x$. For $x\ne t$ these are exactly the members of $H\setminus T$, and for $x=t$ the extra possibility $t$ would give second factor 1.

If $M=2$, then $H$ is a four-group. It is Sylow since any larger 2-subgroup containing it would have a central involution, whose centralizer has order four. In $H$, every nonidentity element has centralizer $H$ by the class hypothesis. Therefore different conjugates of $H$ have trivial intersection. The involutions of $N_G(H)$ are all in $H$ by Sylow conjugacy. As $H$ is not normal in $G$, $N_G(H)$ is strongly embedded.

Henceforth $M\ge4$. For any nontrivial linear character $\lambda$ of $T$ form the virtual character
\[
                 X_\lambda=\operatorname{Ind}_T^G(\lambda-1_T).
\]
It vanishes outside the torus elements. On $T\setminus\{1\}$ its values are $\lambda+\bar\lambda-2$: only conjugators in $H$ contribute. In particular $X_\lambda=X_{\bar\lambda}$. For an irreducible $\chi$ the coefficient in $X_\lambda$ is $m_\chi(\lambda)-m_\chi(1)$ by induction reciprocity, with multiplicities in the restriction to $T$.

There is exactly one nonidentity self-inverse character $\lambda_0$, since the squaring homomorphism on $T$ has kernel of order two. Choose representatives $\lambda_i$ of the $(M-2)/2$ remaining inverse pairs. Write $X_i=X_{\lambda_i}$, including $i=0$. Counting the $r$ copies of $T\setminus\{1\}$ gives
\[
          \langle X_i,X_j\rangle_G
             =2+[i=j]+[i=j=0].                                \tag{1}
\]
Each principal coefficient is $-1$. Once it is removed, the integer coefficient vector has two signed entries for $i>0$ or three for $i=0$. Distinct columns have dot product one after removal.

A second identity will handle the small cases as well. Multiply the class sum of $D$ by itself, take the trace in $X_i$, and divide by $r^2$. Since $\sum_{x\in T}X_i(x)=-2M$ and each torus element occurs as a product $M$ times, the result is
\[
     \sum_{\chi}\langle X_i,\chi\rangle
             \frac{\chi(t)^2}{\chi(1)}
               =-\frac{2M^2}{r}\qquad\text{for every }i.       \tag{2}
\]
A signed irreducible $Y=\pm\chi$ contributes $Y(t)^2/Y(1)$.

## 2. The shape of the columns

We show that there are distinct signed irreducibles, all nonprincipal and with distinct underlying characters, such that
\[
          X_i=-1+A+B_i\quad(i>0),\qquad X_0=-1+A+C+D_0.         \tag{3}
\]
For $M=4$ there is just one ordinary pair. The supports of sizes two and three after principal removal share exactly one entry with its sign, by (1), proving (3).

For larger $M$, any two supports of size two meet in exactly one position with matching sign. Such a family has a common position unless three supports form the edges of a triangle. No fourth distinct support of size two can intersect all three triangle edges in exactly one position. The triangle itself is impossible. If the signed coefficients of $X_0$ measured in the shared signs at the three vertices are $u,v,w$, then $u+v=u+w=v+w=1$ by (1), which is impossible over the integers.

Thus there is a common signed entry $A$ in the ordinary columns. If $X_0$ includes it, (1) forces the same sign and no overlap with the $B_i$. If $X_0$ omits it, it has to include every $B_i$ with matching sign. There are at most three. If there are three then evaluating at 1 gives $3B_i(1)=1$ since all $B_i$ have the same signed degree, impossible.

The last possibility is $M=6$ with $X_0=-1+B_1+B_2+C$. By the coefficient interpretation above, on $T\setminus\{1\}$ we have
\[
              A=-1-\lambda_0,\qquad
              B_i=\lambda_i+\bar\lambda_i+\lambda_0 .
\]
Indeed the differences of the multiplicities from the trivial multiplicity specify the restriction up to a multiple of the regular character of $T$. Since $T$ is cyclic of order six, $\lambda_0(t)=-1$ and the two values $\lambda_i(t)$ are opposite signs. Thus $B_1(t)^2$ and $B_2(t)^2$ are 1 and 9 in some order. The degrees $B_i(1)$ are equal, contradicting (2) for the two ordinary pairs. This finishes (3).

## 3. The order calculation

The same restriction argument applied to (3) gives, off 1 in $T$,
\[
              A=-1,\qquad B_i=\lambda_i+\bar\lambda_i,\qquad
              C=D_0=\lambda_0.
\]
Write $a=A(1)$, $b=B_i(1)$, $c=C(1)$, $d=D_0(1)$. We have $b=1-a=c+d$, and each of $c,d$ is 1 modulo $M$. Comparing (2) for $X_i$ and $X_0$ gives
\[
                        \frac4b=\frac1c+\frac1d.
\]
Consequently $(c-d)^2=0$. Write $c=d=1-Me$, so $a=2Me-1$ and $b=2-2Me$. Here $e$ is integral and nonzero since $A$ is a nonprincipal signed irreducible of a perfect group. Equation (2) now gives
\[
   \frac{2M^2}{r}=1-\frac1a-\frac4b
                  =-\frac{(a+1)^2}{ab},
   \qquad
   r=\frac{(2Me-1)(Me-1)}{e^2}.
\]
Both numerator factors are coprime to $e$, forcing $e=\pm1$. Set
\[
        \delta=-e,\qquad q=2M+\delta,\qquad R=M+\delta .
\]
Then
\[
            a=-\delta q,\quad b=2\delta R,\quad
            r=qR,\qquad |G|=2MqR=q(q^2-1)/2.                  \tag{4}
\]
The three integers $M,q,R$ are pairwise coprime and $q,R$ are odd.

## 4. The two kinds of remaining elements

Call an element **remaining** if it is neither 1 nor a torus element. If an element commutes with a torus element it is itself 1 or a torus element, by §1. Consequently the centralizer of a remaining element $y$ has odd order and all its nonidentity elements are remaining. Its order $c_y$ is coprime to $M$. Indeed any prime dividing $M$ has its full prime part of $|G|$ in $H$ by (4). A member of that prime order would be conjugate into $H$.

The character $A$ is rational-valued. The cyclotomic automorphisms permute the ordinary columns and fix $X_0$. The unique common signed irreducible in all columns other than the signed principal one is $A$, so every such automorphism fixes it. Thus $A(y)$ is a rational algebraic integer, hence integral. On remaining elements every $B_i$ equals $1-A$. Write $c_y=c_q c_R$ with $c_q\mid q$, $c_R\mid R$. The central class sum at $y$ acts on an ordinary irreducible of degree $d$ by the algebraic integer $[G:C_G(y)]\chi(y)/d$. The two signed characters $A,B_i$ therefore give
\[
                 c_q\mid A(y),\qquad c_R\mid 1-A(y).
\]
Column orthogonality gives $A(y)^2\le c_y$ and $(1-A(y))^2\le c_y$. Since $c_q,c_R$ are coprime and $c_y>1$, they differ. If $c_q>c_R$ then $A(y)=0$ and $c_R=1$. Otherwise $A(y)=1$ and $c_q=1$.

Call these the $q$-elements and the $R$-elements respectively, always excluding 1. This agrees with their orders dividing $q$ and $R$. The sum of $A$ over the group is zero, and $A$ is $-1$ on the $(M-1)r$ torus elements. Hence the numbers of $R$-elements and $q$-elements are respectively
\[
                   qM(R-1),\qquad q^2-1.                      \tag{5}
\]
Every $q$-element has centralizer of order exactly $q$. Otherwise its conjugacy class would have size at least $3|G|/q>q^2-1$, since $q$ is odd. There are precisely two classes of $q$-elements.

It follows already that $q$ is a prime power. If two distinct primes divided it, take an element of the first prime order and then an element of the second prime order in its centralizer of order $q$. Their product gives a third order among $q$-elements, impossible. Write $q=p^f$.

## 5. Selecting a large odd centralizer

For a remaining element $y$ write $i(y)$ for the number of pairs of involutions with product $y$. By §1 the sum of $i(y)$ over the $r(M+1)-1$ remaining elements is
\[
 r\big(r-1-M(M-1)\big)=
 \begin{cases}
     rM(M+4) & \delta=1,\\
     rM(M-2) & \delta=-1 .
 \end{cases}
\]
Thus some $y$ satisfies $i(y)>M+1$ in the positive case and $i(y)>M-3$ in the negative case, by multiplication of these bounds by $r(M+1)-1$. Conjugate so that $t$ inverts $y$ and set $E=C_G(y)$.

The odd group $E$ has no fixed point under $t$ other than 1 since $H$ contains no remaining element. Thus $t$ inverts $E$ and $E$ is abelian. Indeed the map $h\mapsto h^{-1}h^t$ is injective, hence onto, and its image is inverted by $t$. For every $z\in E\setminus\{1\}$, the same argument makes $C_G(z)$ abelian. Since it contains $y$ it equals $E$. Distinct conjugates of $E$ therefore intersect trivially. The inverting involutions for $y$ are exactly $Et$, giving $i(y)=|E|$.

Set $N=N_G(E)$. Every involution in $N$ inverts $E$, by the same fixed-point argument since every involution centralizer is conjugate to $H$. Thus the involutions of $N$ are exactly $Et$ and are conjugate under $E$ by odd order. This gives $N=E\,C_N(t)$ with trivial intersection of the factors. Further, $F=C_N(t)$ lies in $T$, because any involution in $H\setminus T$ normalizing $E$ would invert it and multiply by $t$ to give a member of $E\cap H=1$. The group $F$ acts freely on $E\setminus\{1\}$ by $C_G(z)=E$. In particular
\[
                   |F|\mid M,\qquad |F|\mid |E|-1.
\]

If $\delta=1$, then $|E|>M+1=R$, so $|E|=q$. Counting the disjoint nonidentity parts of the conjugates of $E$ in (5) gives
\[
                 \frac{2MR}{|F|}(q-1)\le q^2-1.
\]
Since $q+1=2R$ this forces $F=T$ and equality. We have an abelian Sylow $p$-subgroup $Q=E$ with $q+1$ conjugates intersecting pairwise trivially and $N_G(Q)=Q T$.

Suppose $\delta=-1$. Then $|E|\ge M-1$ by oddness. If $|E|=q$, its complement order divides $\gcd(M,q-1)=2$, hence equals two. The same counting inequality would imply $MR\le q+1=2M$, impossible since $M\ge4$. Therefore $|E|=R$. Every $R$-element belongs to a conjugate of $E$. Indeed take a prime-order power, conjugate it into $E$ by the full prime part of $|G|$ there, and use its centralizer $E$. Counting against (5) now gives $|F|=2$. Thus $N_G(E)=E\rtimes\langle t\rangle$ with inversion. The total pair count on remaining elements is $rM(M-2)=qM(R-1)R$. This is already exhausted by the $R$-elements, each inverted by $R$ involutions. Hence **no $q$-element is inverted by an involution**.

## 6. The Sylow subgroup in the negative case

Continue with $\delta=-1$. Every normalizer of a nontrivial $p$-subgroup has odd order. An involution there would have no fixed point off 1 in the subgroup and would invert it, contrary to §5.

For any odd-order subgroup $L$ and prime $\ell\mid R$, a Sylow $\ell$-subgroup $Y$ of $L$ can be placed in $E$ by conjugation. If $Y\ne1$, its normalizer lies in $N_G(E)$ since $C_G(Y)=E$. Thus $N_L(Y)$ centralizes $Y$, as it has odd order. The transfer criterion gives a normal $\ell$-complement in $L$.

For every **odd** $\ell\mid M$ a Sylow $\ell$-subgroup of $L$ lies, after conjugation, in $T$. If nontrivial its normalizer lies in $H$ by the intersection hypothesis, and the odd-order part of that normalizer lies in $T$, which is abelian. The normal $\ell$-complement argument therefore applies to $L$ for all primes other than $p$ dividing its order, whether from $M$ or $R$. Intersecting these normal complements gives a normal Sylow $p$-subgroup, since the intersection has index prime to $p$ by the diagonal map into the product of quotient groups.

Take distinct Sylow $p$-subgroups $Q,Q'$ with intersection $Z$ of largest order. Such subgroups exist by simplicity. If $Z\ne1$, then $L=N_G(Z)$ has odd order by the preceding argument and hence a normal Sylow $p$-subgroup.

Now $N_Q(Z)$ and $N_{Q'}(Z)$ strictly contain $Z$ by the normalizer property. Each is Sylow in $L$. For the first, any Sylow subgroup of $L$ containing it lies in some Sylow $p$-subgroup of $G$ meeting $Q$ in more than $|Z|$ elements, necessarily $Q$ by maximality. The second is identical with $Q'$ in place of $Q$. This contradicts uniqueness in $L$, since the two normalizers intersect in $Z$. Hence $Z=1$.

Every nonidentity element of $Q$ has centralizer of order $q$, a Sylow $p$-subgroup containing it, necessarily $Q$. Thus $Q$ is abelian. By (5) it has $q+1$ conjugates and $|N_G(Q)|=qR$.

## 7. Determining the projective action

In both cases let $\Omega$ be the $q+1$ conjugates of $Q$ and put $\infty=Q$. The conjugation action is faithful by simplicity. The subgroup $Q$ acts regularly on the other $q$ points. Indeed its intersection with the stabilizer of a different point $Q'$ lies in $Q'$ since $Q'$ is normal Sylow in its stabilizer. The intersection is trivial. Put $B=N_G(Q)$ and let $C$ be the stabilizer in $B$ of a second point $0$. Then $B=Q\rtimes C$ and $|C|=(q-1)/2$. Every nonidentity member of $C$ acts without a nonidentity fixed element on $Q$, because $C_G(z)=Q$ for $1\ne z\in Q$.

In the positive case choose $0$ fixed by $t\in T$. The set of $q$ points other than $\infty$ has odd size, so such a point exists. It is unique there, since $Q$ is regular and $t$ inverts $Q$. Thus $T$ fixes $0$ and $C=T$. In the negative case $|C|=R$ is odd. The normal-complement argument of §6 for the primes dividing $R$ shows that $C$ has a normal complement for each of its primes. The diagonal map into the product of the quotients by these complements is an isomorphism by orders. Each quotient is isomorphic to a Sylow subgroup, which is abelian by conjugacy into $E$. Thus $C$ is abelian, contained in the centralizer of any of its nonidentity elements and therefore conjugate to $E$ by orders.

In either case $N_G(C)$ is generalized dihedral, with complement of order two. The only points fixed by $C$ are $0,\infty$, since $C$ acts freely on the other points by the regular action of $Q$. Every element outside $C$ in its normalizer is therefore an involution $w$ swapping these two points and inverting $C$.

There is no proper nontrivial $C$-invariant subgroup of $Q$. It would have at least $(q-1)/2$ nonidentity elements and order at most $q/p$, impossible. The subgroup killed by $p$ in the abelian group $Q$ now shows that $Q$ is elementary abelian. On this vector space over $\mathbb F_p$, the commutative algebra generated by $C$ is a field. Each of its nonzero members has $C$-invariant kernel, necessarily zero, so is invertible with its inverse also in the algebra by finite powers. Evaluation on any nonzero vector is injective with nonzero $C$-invariant image, hence bijective onto $Q$. This identifies $Q$ with the additive group of a field $k$ of order $q$, and $C$ with the subgroup of nonzero squares, by its index two. Identify the $q$ finite points with $k$ via the regular translations of $Q$, using the chosen $0$ as origin.

Since $w$ inverts $C$, on each square class in $k^\times$ it has the form $x\mapsto a/x$ with potentially different constants. If $\delta=-1$, no involution fixes any point because $B$ has odd order. Thus $w$ interchanges the two square classes. Otherwise the square class would be preserved with square coefficient, which has a square root in that class because $-1$ is nonsquare. Since $w$ is an involution the two coefficients are equal. They are nonsquare, so multiplying $w$ by a member of $C$ gives $x\mapsto -1/x$.

For $\delta=1$, every involution fixes two points by conjugacy to $t$. Therefore $w$ preserves the two square classes. Normalize the coefficient on squares to $-1$ by multiplication by $C$, since $-1$ is square. The permutation $w u$ with $u:x\mapsto x+1$ cycles $\infty,0,-1$ in that order. Its cube fixes three points, hence is identity since the action is doubly transitive with a two-point stabilizer free on all other points. Consequently $w u w=u^{-1} w u^{-1}$. Choose a nonzero square $x$ such that $x-1$ is nonsquare. Such an $x$ exists since otherwise the squares with zero adjoined would be invariant under translation by $-1$, whereas their size $(q+1)/2$ is prime to $p$. Writing $a$ for the coefficient on nonsquares, evaluation at $x$ gives
\[
                  \frac{a x}{x-1}=-1+\frac{a}{x-1}.
\]
Thus $a=-1$ also.

We have obtained translations, square scalings and $x\mapsto-1/x$. These are projective determinant-one maps. They generate the action of $G$ since they contain $B$ and act transitively. They also generate the full projective special linear group by eliminating the lower-left entry of a determinant-one two-by-two matrix with these operations. Equivalently, counting determinant-one matrices gives $q(q^2-1)$ and the scalar kernel has size two, giving (4). This constructs the required isomorphism.

## 8. Arithmetic implementation and the local input

The ordinary characters in §§1–4 use only induction by finite coset sums, the finite cyclotomic splitting and integral class-sum eigenvalues of v2 §27. The integrality argument can use the characteristic polynomial of the integer class-sum matrix in the regular representation. Rationality follows by summing over the finitely many cyclotomic automorphisms, as in B3.2. The restriction calculation uses finite multiplicity lists. All centralizer sizes, primes, normalizers, conjugates, quotient intersections and orbit counts are obtained by bounded table operations. The additive field construction enumerates sums of scalar multiples of the at most $q$ action matrices in $C$, since their product stays in $C$. The isomorphism is tabulated by matching the resulting permutations of $\Omega$ with the projective matrices. Thus each induction in this argument uses a finite trace as in v2 §2.

For application, a sufficient local input for the intersection condition is $C_G(x)\le H$ for each nonidentity odd-order element $x\in T$. If $T\cap T^g$ contains an even-order element, its involution is both $t$ and $t^g$. If it contains a nonidentity odd-order $x$, its centralizer lies in $H$ and equals $T$ by inversion. It therefore contains just one involution, again giving $t=t^g$. In either case $g\in H$. In particular it suffices to control the centralizers of the nonidentity elements in the odd part of $T$. Establishing the required centralizer structure in the general dihedral case, or identifying $A_7$, is a separate local problem.
