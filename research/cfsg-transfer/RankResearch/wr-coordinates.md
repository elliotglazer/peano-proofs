# Coordinates, including the smallest center

Assume (1) of [the unitary action argument](wr-unitary.md) and retain its notation and conclusions. We prove
\[
           G\simeq\operatorname{PSU}_3(q),\qquad d=(3,q+1)
\]
for every odd $q\ge3$. The assumptions allow $s=(q+1)/d=2$. For that size the center acting on a point outside its fixed circle has only two images, and the center acting on an additive plane supplies no scalar of order greater than two. We give the needed replacements for both uses in the earlier [coordinate proof](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/unitary-chart.md), and verify generation before comparing orders.

## 1. The regular action outside a circle

Let $\Omega$ be the point set. Call an involution fixed set a circle. Every circle has size $q+1$ by conjugacy. Every pair of distinct points belongs to exactly one circle, since its pointwise stabilizer is conjugate to the cyclic $X$ and has a unique involution. In particular each circle determines its involution. Write $\Delta=\operatorname{Fix}(z)$. Identifying finite points with $P$ by $g\mapsto g0$, circles through $\infty$ are precisely $\infty$ together with a coset of $U$. Indeed translating $\Delta$ by $P$ already supplies the circle through $\infty$ and each other point.

We show that $L$ acts regularly on $\Omega\setminus\Delta$. If $g\in L$ fixes an outside point $a$, it also fixes $za\ne a$. Write $X_*$ for their pointwise stabilizer and $i$ for its involution. Then $i\ne z$, and $z$ interchanges the pair, hence normalizes $X_*$ and commutes with $i$. The action of $H_i=C_G(i)$ on its fixed circle is the rational line action transported from $\Delta$ by an element taking the ordered pair $\infty,0$ to $a,za$. Under this transport $X_*$ is the full inverse image of the pointwise projective pair stabilizer. Therefore $C_{X_*}(z)=Z_i$ by the interchanger calculation (5) in [the action argument](wr-unitary.md). Thus $g\in L\cap Z_i=1$ by (8) there. This proves freeness even when $s=2$. Now $|L|=q(q^2-1)=|\Omega\setminus\Delta|$, giving regularity.

## 2. Simultaneous coordinates

Let $V$ be a two-dimensional vector space over $F$. Label one outside point by an ordered basis $(x,y)$ of $V$ and extend by the regular action of $L=\operatorname{SL}_2(F)$ on columns. The outside points are exactly the ordered pairs with the same alternating determinant as the chosen one.

For each $h\in H$, choose a rational matrix $A\in\operatorname{GL}_2(F)$ giving the projective action on $\Delta$. By (3) of the action argument $h$ acts by conjugation on $L$ as $A$ does. On outside columns its action then has the form
\[
                  \binom{x}{y}\longmapsto A\binom{B x}{B y}
 \tag{1}
\]
for a unique $F$-linear $B\in\operatorname{GL}(V)$ once $A$ is fixed. Take $B$ sending the initial basis to the pair obtained from its image after applying $A^{-1}$. The conjugation identity gives (1) on every translate. The determinant condition is $\det B\det A=1$. Changing $A$ by a scalar multiplies $B$ by its reciprocal. Thus $h\mapsto [B]$ is a homomorphism into $\operatorname{PGL}(V)$, since the rational row operations commute with simultaneous linear operations on both entries. The kernel is exactly $L$. Certainly $L$ is killed. If $B$ is scalar, absorbing it into $A$ gives a determinant-one matrix inducing the action on both $\Delta$ and its complement, hence giving $h$ by faithfulness.

The image is cyclic of order $s$. Choose a lift $B_0$ of a generator as in (1). Its characteristic polynomial is irreducible.

* For $s>2$, $p\nmid s$ excludes a nontrivial projective unipotent and a split semisimple projectivity would have order dividing $q-1$, impossible since $s\mid q+1$.
* For $s=2$, $d$ odd implies $q\equiv1\bmod4$. The associated $A$ has nonsquare determinant, since $H$ maps onto the entire projective group on $\Delta$, the image of $L$ being exactly the determinant-square subgroup of index two. Hence $\det B_0$ is nonsquare. A nonscalar matrix whose square is scalar has trace zero by the quadratic matrix identity. Its characteristic polynomial is $t^2+\det B_0$, irreducible since $-1$ is square in $F$.

Identify $V$ with $K$ using the field $F[B_0]$ of order $q^2$ and the span of any nonzero vector over this field. Each $B$ is an $F$-scalar times a power of $B_0$, so acts as multiplication by some $c\in K^\times$. The determinant is $N(c)$. The nonzero alternating form $x\bar y-\bar x y$ now gives the outside coordinates
\[
       (x,y)\in K^2,\qquad x\bar y-\bar x y=2\lambda,\qquad
       0\ne\lambda\in K,\quad\bar\lambda=-\lambda.
 \tag{2}
\]
Indeed this form takes values in the one-dimensional trace-zero subspace, and vanishes exactly on dependent pairs. The action in (1) becomes $c A$ with $N(c)\det A=1$. This is the actual action obtained from the outside labels. There is no presupposed choice of a scalar lift for the quotient by $D$.

Write
\[
          x=(m+\lambda/N(y))y,\qquad m\in F,\quad y\in K^\times.
\]
The translations $u_b$ add $b$ to $m$ and leave $y$ unchanged. For $X$ take $A=\operatorname{diag}(a,1)$, so that $a=1/N(c)$ and the action is
\[
                      y\mapsto c y,\qquad m\mapsto m/N(c).
 \tag{3}
\]
Its multiplier on $y$ is faithful, since $c=1$ makes the action trivial everywhere. Thus $c$ ranges over the subgroup $T_0\le K^\times$ of index $d$, containing $F^\times$ because $q-1\mid |T_0|$. We use
\[
               w=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\in L
\]
which interchanges $\infty,0$, acts as $(x,y)\mapsto(-y,x)$ and satisfies $w^2=z$. In particular $z$ fixes $m$ and negates $y$.

Each noncentral involution of $H$ has its circle outside $\Delta$ by Section 1 of the action argument. Its matrix $cA$ from (1) squares to the identity, since the columns in (2) span $K^2$ over $K$ (use a column and its translate by $u_1$). Its projective part is nonidentity and its fixed vectors lie on its eigenline of eigenvalue one. Thus $x/y$ is constant on its circle, so both $m$ and $N(y)$ are fixed. Each of the sets
\[
                         m=m_0,\qquad N(y)=n
         \qquad (m_0\in F,\ n\in F^\times)
 \tag{4}
\]
has $q+1$ points. There are $q(q-1)$ such sets, exactly the number $|H|/|T|$ of noncentral involutions of $H$. Pair uniqueness ensures that their circles are distinct. Thus all sets in (4) are circles.

## 3. An affine plane and its arcs

Let $M=P/U$ with the additive notation for its abelian operation. There are no proper nontrivial $X$-invariant subgroups. Indeed the order $p^b$ of such a subgroup would satisfy $(q^2-1)/d\mid p^b-1$ by freeness, impossible for $0<b<2f$ by Section 4 of the action argument. Applying this to the elements killed by $p$ shows that $M$ is elementary abelian and the action irreducible. The algebra over $\mathbf F_p$ generated by one generator of $X$ is a field. Every nonzero member has invariant kernel and image, hence is invertible, with inverse given by a power. Every nonzero vector spans $M$ over this field by irreducibility. Thus its order is $q^2$, and $M$ may be regarded as the additive group of $K$ with $X$ acting by scalars. This is the construction of [I, c03:scalar](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/OddOrder/03-characters.tex).

Project the finite points to $M$ using the labels $g0$ with $g\in P$. The fibers off $\Delta$ are the $U$-orbits, indexed by $y\ne0$, since $u_b$ adds $b$ to $m$. Reserve $y=0$ for the fiber $U$. The projection gives a bijection
\[
          f_*:K\longrightarrow K,\qquad f_*(0)=0,\qquad
          f_*(c y)=\beta(c) f_*(y)\quad(c\in T_0)
\]
where $\beta$ identifies the scalar image in (3) with the scalar image on $M$. The identity $\beta(F^\times)=F^\times$ follows from uniqueness of the cyclic subgroup of order $q-1$. In particular $f_*$ permutes lines through zero as a family and $f_*(-y)=-f_*(y)$.

For $n\in F^\times$ set
\[
                        D_n=\{f_*(y):N(y)=n\}.
\]
These $q+1$ points are symmetric about the origin. Choose $a\in D_n$, take any circle in (4) projecting to $D_n$, and translate it by the unique element of $P$ taking the point above $a$ to $0$. Its new projection is $D_n-a$. Its image by $w^{-1}$ contains $\infty$ and avoids $0$, so consists of $\infty$ and a fiber $y=y_0\ne0$. Applying $w$ back and using $y\mapsto x$ gives
\[
          D_n-a=\{0\}\cup f_*(\mathcal L_{y_0}),\qquad
          \mathcal L_{y_0}=\{(m+\lambda/N(y_0))y_0:m\in F\}.
 \tag{5}
\]
These $\mathcal L_{y_0}$ are all the affine $F$-lines avoiding zero. Indeed their directions first determine $y_0$ up to a factor $b\in F^\times$, and that replacement changes the offset $\lambda y_0/N(y_0)$ by $1/b$. The offset and $y_0$ are linearly independent over $F$. Thus the line determines $b$ as well, and there are $(q+1)(q-1)=q^2-1$ lines avoiding zero.

All of them occur in (5). There are $q^2-1$ choices of $(n,a)$. Equal left sides would be symmetric about both $-a$ and $-a'$ and hence invariant under translation by $2(a-a')$. The size $q+1$ is prime to $p$, forcing $a=a'$ and then $n=n'$ by disjointness of the $D_n$. Finally no three points of any $D_n$ are collinear. Translate one to zero and use (5), since a line avoiding zero meets any given line through zero in at most one point and $f_*$ permutes the latter family.

## 4. One norm for all the arcs

First we recall the tangent calculation for $q+1$ points in the projective plane over $F$ with no three collinear. Each point $A$ has exactly one tangent, since the remaining $q$ points account for $q$ distinct secants through $A$. Choose a representative vector and a nonzero linear form $\tau_A$ cutting out the tangent for each point. Use the vectors for any three distinct points $A,B,C$ as a basis. The remaining $q-2$ points have all coordinates nonzero. The ratios of second to third coordinates exhaust $F^\times$ except the tangent ratio $-\tau_A(C)/\tau_A(B)$, by counting lines through $A$. The product over $F^\times$ is $-1$ by inverse pairing, so the product of these ratios is $\tau_A(B)/\tau_A(C)$. Cycling through the three coordinates and multiplying gives
\[
       \tau_A(B)\tau_B(C)\tau_C(A)
                  =\tau_A(C)\tau_C(B)\tau_B(A).
\]
Rescale all forms to give $\tau_A(B)=\tau_B(A)$ for all pairs, first enforcing it with one fixed point and then using the identity. Define a symmetric bilinear form by these tangent values on the three basis vectors. Its matrix has diagonal zero, and determinant twice the product of the three off-diagonal entries, nonzero in odd characteristic. For every other point $D$, evaluation against $D$ agrees with $\tau_D$ on the three basis vectors by symmetry and hence everywhere. Thus the form vanishes quadratically at every point of the set.

Apply this calculation to each $D_n$ in the affine part of the projective plane. In affine coordinates the linear term of the conic equation vanishes, since comparison at $v,-v$ kills that term on $D_n$ which spans the plane. The homogeneous three-variable form now has block diagonal matrix, with binary quadratic part and constant as its blocks. Both blocks are nonsingular. Normalize the constant to $-1$, obtaining $Q_n(v)=1$. The binary quadratic $Q_n$ is anisotropic. Otherwise it would be a nonzero multiple of a product of two independent linear coordinates and have only $q-1$ points at value one. Indeed in coordinates starting with a nonzero zero of $Q_n$ its equation is $bxy+cy^2$ with $b\ne0$ by nonsingularity. An anisotropic binary form diagonalizes by completing a square and has shape $a(x^2-t y^2)$ with $t$ nonsquare. By adjoining $\sqrt t$ and scaling the target coordinate by a member of norm $a$, it becomes $N$ after an invertible $F$-linear change of coordinates on $K$. Thus its level at one has exactly $q+1$ points and is all of $D_n$.

We must use **one** change of coordinates for every $n$. From the construction
\[
                  D_{b^2 n}=\beta(b)D_n \qquad(b\in F^\times).
\]
Let $r$ be a nonsquare in $F^\times$. The union with square subscripts is exactly the set where $Q_1$ takes nonzero square values. The union with nonsquare subscripts is the corresponding set for $Q_r$. Indeed $\beta$ permutes the nonzero $F$-scalars. The two sets partition the punctured plane. As neither quadratic vanishes away from zero,
\[
                Q_1^{(q-1)/2}=-Q_r^{(q-1)/2}
 \tag{6}
\]
as functions. This is a polynomial identity, by applying the univariate root bound successively since the separate degrees are less than $q$. The polynomial $t^{(q-1)/2}+1$ has precisely the $(q-1)/2$ nonsquares as roots in $F$. Factoring (6) accordingly and using that a polynomial ring over a field has no zero divisors shows $Q_1=a Q_r$ for a nonsquare $a\in F^\times$. Hence after one $F$-linear change $B_1$ making $Q_1$ the norm, all $B_1 D_n$ are norm levels. This reasoning includes $q=3$, where (6) is already linear in the two forms.

## 5. The additive coordinate

Write $f_0=B_1 f_*$, so $f_0$ still permutes lines through zero and $f_0(b y)=\beta(b)f_0(y)$ for $b\in F^\times$. Set
\[
            g(0)=0,\qquad g(y)=1/f_0(y) \quad (y\ne0).
\]
This bijection takes each affine line to a line. For a line avoiding zero, apply $B_1$ to (5). Its image under $f_0$ now consists of the nonzero $v$ with $N(v+a_0)=N(a_0)$ for $a_0=B_1 a\ne0$. Dividing by $N(v)$ gives $1+a_0/v+\bar a_0/\bar v=0$, an affine line in $1/v$ avoiding zero. Lines through zero are preserved as a family since inversion also has this property.

The map $g$ is additive. A bijection on a finite affine plane taking lines to lines preserves parallelism by disjointness. Apply the parallelogram construction for two independent vectors. For dependent nonzero $v,v'$ with $v+v'\ne0$ take a vector $u$ off their line. Computing $g(v+v'+u)$ first for the pair $v+v',u$ and then for $v,v'+u$ proves additivity there too. For $v'=-v$ use oddness of $g$. Also
\[
   g(b y)=\sigma(b)g(y),\qquad
   \sigma(0)=0,\quad \sigma(b)=\beta(b)^{-1}\quad(b\in F^\times).
\]
This gives a field automorphism $\sigma$ of $F$, multiplicative by definition and additive by evaluating on a fixed nonzero vector.

There is a constant $c_0\in F^\times$ with
\[
                      N(g(y))=c_0\sigma(N(y)).
 \tag{7}
\]
Indeed $g$ maps norm levels to norm levels, so choose $c_0$ as the value for $N(y)=1$. If $q=3$, there are precisely two nonzero levels and $\sigma$ is the identity. The other must go to $-c_0$, proving (7). If $q\ge5$, extend $\sigma$ to $K$ by the same Frobenius power, using [I, c03:finite](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/OddOrder/03-characters.tex). Composing the output of $g$ with the inverse of this extension gives an $F$-linear map. Thus $\sigma^{-1}N(g(y))-\sigma^{-1}(c_0)N(y)$ is a binary homogeneous quadratic over $F$. It vanishes on at least $(q+1)/2\ge3$ directions by taking $N(y)=1$, since each direction contains at most two such vectors. A nonzero binary quadratic vanishes on at most two directions by the root bound, including the possible direction at infinity. This proves (7).

We may now use
\[
             Y=1/y\quad(y\ne0),\qquad Y=0\quad\text{for the coset }U
 \tag{8}
\]
as an additive coordinate on $M$. To see this explicitly, for nonzero $Y$ one has
\[
      f_0(1/Y)=\frac{1}{g(\bar Y/N(Y))}
           =\frac{\sigma(N(Y))}{g(\bar Y)}
           =\frac{\overline{g(\bar Y)}}{c_0}
\]
by (7). The last expression is additive, also at zero. As $B_1$ is linear and $f_*$ gave the original additive label, this proves the assertion.

## 6. Determining the central coordinate

Each coset $Y\in P/U$ has a unique representative $s_Y$ inverted by $z$. Indeed $z$ negates $Y$, and if conjugation takes a representative $h$ to $h^{-1}u$ with $u\in U$, multiply $h$ by the unique square root of $u^{-1}$ in the central odd group $U$. This gives $s_0=1$ and $s_{-Y}=s_Y^{-1}$. Write
\[
               s_Y s_{Y'}=s_{Y+Y'}u_{b(Y,Y')}.
\]
Conjugating this equality by $z$ and comparing with the inverse in reverse order gives $b(Y',Y)=-b(Y,Y')$. In particular the diagonal vanishes. As $P'\le U\le Z(P)$, the commutator of $s_Y,s_{Y'}$ depends just on their cosets and is additive in both variables by the commutator identities. Its parameter in $U$ is $2b(Y,Y')$ on taking $[x,y]=x^{-1}y^{-1}xy$. Hence $b$ is biadditive.

Write $\rho(Y)$ for the coordinate $m$ of $s_Y0$ for $Y\ne0$, and put $\rho(0)=0$. On $\Delta$ use $m=v$ for $u_v0$. Then $s_Yu_v0$ has $m=v+\rho(Y)$ by centrality, and $\rho(-Y)=\rho(Y)$ since $z$ fixes $m$. For an outside point with coordinates $Y,m$, the permutation $w$ sends them to
\[
       Y_1=\frac{Y}{m+\lambda N(Y)},\qquad
       m_1=\frac{-m}{N(m+\lambda N(Y))}.
 \tag{9}
\]
This follows from $y_1=x$ and $x_1/y_1=-y/x$ by taking the $F$-part of the latter ratio.

Fix $Y\ne0$ and consider the circle with $m=0$ over the vectors $Y'$ of norm $N(Y)$. This is one of (4) because $N(y)=N(Y)^{-1}$. Translate by the inverse in $P$ of its point above $Y$. For $Y'\ne Y$ the translated point has
\[
       R=Y'-Y,\qquad
       m_R=\rho(Y)-\rho(Y')-b(Y,Y')+\rho(R).
\]
The translated circle contains $0$ and avoids $\infty$. Its image by $w$ consists of $\infty$ and a single fiber different from the one for $U$. Therefore (9) gives
\[
        m_R+\lambda N(R)=C R
\]
with the same nonzero $C\in K$ for all these $R$. Subtract the conjugate equation and use $N(Y+R)=N(Y)$ to get
\[
         C R-\bar C\bar R=2\lambda N(R)
                  =-2\lambda(R\bar Y+\bar R Y).
\]
There are $q\ge3$ such $R$, and they span the plane over $F$, since a norm equation on any affine line has at most two roots by its nonzero quadratic leading coefficient. Both extremes are $F$-linear in $R$, so equality holds on all of $K$. Evaluating at $1$ and at $\lambda$ gives $C=-2\lambda\bar Y$. Substituting back yields
\[
       \rho(Y)-\rho(Y')+\rho(Y'-Y)
                   =b(Y,Y')+\lambda(Y\bar Y'-\bar Y Y').
 \tag{10}
\]
Exchange $Y,Y'$ and add. The right sides cancel and $\rho$ is even, giving $2\rho(Y'-Y)=0$. All nonzero differences occur by taking $Y'=-Y$. Hence $\rho=0$.

For a fixed nonzero $Y$ the vectors $Y'$ with $N(Y')=N(Y)$ span $K$ over $\mathbf F_p$. Their span is stable under the norm-one group of order $q+1$. The $\mathbf F_p$-algebra generated by this group is a subfield by finiteness, and every proper subfield has size at most $q$ by the degree formula. Hence the span is stable under all of $K$. Equation (10), also true for $Y'=Y$, now extends by biadditivity and gives the law
\[
       (Y,v)(Y',v')=
        \bigl(Y+Y',\,v+v'-\lambda(Y\bar Y'-\bar Y Y')\bigr)
 \tag{11}
\]
in the coordinates $s_Yu_v$. In particular, the central coordinate equals $m$.

## 7. Matrices and generation

Put $\kappa=1/(2\lambda)$. Use the Hermitian form with matrix
\[
        J_\lambda=\begin{pmatrix}
        0&0&\kappa\\0&1&0\\-\kappa&0&0\end{pmatrix}.
\]
The isotropic lines are $\infty=\langle e_1\rangle$ and the lines represented by
\[
                    (v+\lambda N(Y),Y,1)^{\mathsf T}
                         \quad(v\in F,\ Y\in K).
\]
For last coordinate zero the middle one must vanish. For last coordinate one, the first coordinate $x$ satisfies $\kappa(\bar x-x)+N(Y)=0$, as stated. Identify this line with the point $(Y,v)0$. Define
\[
       U(A,b)=\begin{pmatrix}
        1&2\lambda\bar A&b+\lambda N(A)\\
        0&1&A\\0&0&1
       \end{pmatrix},\qquad
       W=\begin{pmatrix}0&0&-1\\0&1&0\\1&0&0\end{pmatrix}.
\]
Both have determinant one and preserve $J_\lambda$. For the first matrix the second column has length one and pairs with the third by $-2\lambda\kappa A+A=0$. The third is isotropic and the pairings with the first column are unchanged. The signed interchange $W$ preserves the alternating end block and fixes $e_2$. The first matrix on finite points gives (11) with left factor $(A,b)$, because
\[
     b+\lambda N(A)+v+\lambda N(Y)+2\lambda\bar A Y
            =b+v-\lambda(A\bar Y-\bar A Y)+\lambda N(A+Y).
\]
Dividing by the new last coordinate for $W$ gives (9) off $\Delta$, and on $\Delta$ the map $v\mapsto-1/v$ interchanging $0,\infty$. Thus these matrices give exactly the permutations from $P,w$.

Inside $G$, the subgroup generated by $P,w$ contains the Sylow $p$-subgroup at $0$ and thus, by conjugation by $P$, all the Sylow $p$-subgroups. It is all of $G$ by simplicity. To identify the full matrix image without assuming $d$ we also prove generation in the opposite direction.

Let $S=\operatorname{SU}(J_\lambda)$. The subgroup generated by our matrices is transitive on isotropic lines. In $S$, the stabilizer of the **vector** $e_1$ consists exactly of the $U(A,b)$. To see this, preservation of the perpendicular plane and the pairing with $e_1$ gives upper triangular shape with first and third diagonal entries one. The middle entry is one by determinant one. Orthogonality of columns two and three fixes the entry $2\lambda\bar A$, and the length of column three gives the entry $b+\lambda N(A)$.

Every $r\in K^\times$ occurs as the multiplier on $e_1$ of a word in the matrices. Choose
\[
              b=(r+\bar r)/2,\qquad N(A)=(r-\bar r)/(2\lambda)
\]
using norm surjectivity, with $A=0$ allowed. Then $W U(A,b) W e_1=(-1,A,r)^{\mathsf T}$. This vector is isotropic, so after division by $r$ it equals $V e_3$ for some $V=U(A',b')$. Consequently
\[
                 W^{-1} V^{-1} W U(A,b) W e_1=r e_1.
\]
Thus the generated subgroup contains the full line stabilizer and by transitivity equals $S$. It also follows that $|S|=(q^3+1)(q^2-1)q^3$.

An element acting trivially on the isotropic lines preserves both end lines and their common perpendicular $\langle e_2\rangle$, hence is diagonal. Preserving the lines of $(1,0,1)$ and $(\lambda,1,1)$ makes it scalar. The scalar kernel has order $(3,q+1)$ by the determinant and norm conditions. As the permutation image is the centerless $G$, this kernel is also the whole center of $S$. Comparing the resulting order with (4) of [the action argument](wr-unitary.md) proves $d=(3,q+1)$ and $G\simeq\operatorname{PSU}_3(q)$.

All choices here range over a group table, point pairs or triples, subgroups, linear maps on a plane or field elements. The polynomial in (6) has degree $q-1$, and the tangent construction needs only $q+1$ representative points and their forms at a time. The calculations use no theorem on the classification of ovals, unitals or doubly transitive groups.
