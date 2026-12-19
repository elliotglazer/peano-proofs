# Unitary recognition by projecting the fixed sets of involutions

We finish the negative sign of [sd-action.md](sd-action.md) by reconstructing the unitary coordinates. The argument uses the regular action of the special plane group on the points outside an involution fixed set. Projecting other fixed sets gives ovals in an affine plane of odd order. Their elementary tangent calculation determines the coordinates, including when the diagonal group has index three in the multiplicative group of a quadratic field.

Here are the precise inputs. Let $q=p^f$ be odd, $q\ge7$, $d=(3,q+1)$. Let $G$ be nonabelian simple of order $q^3(q^3+1)(q^2-1)/d$ with one involution class. Suppose we have the following data from [sd-action.md](sd-action.md).

* There is a faithful doubly transitive action on $\Omega$ of size $q^3+1$, with $G_\infty=P\rtimes X$ and $P$ regular off $\infty$. Here $P$ is Sylow of order $q^3$, $X$ cyclic of order $(q^2-1)/d$, with unique involution $z$.
* In $H=C_G(z)\cong\operatorname{GU}_2(q)/C_d$ let $Z=Z(H)$ have order $(q+1)/d$ and $L\cong\operatorname{SL}_2(q)$ be the determinant-one plane group. We have $Z\le X$. In the rational projective coordinates of [sd-models.md §1](sd-models.md) the subgroup $X$ maps to the split diagonal torus of $\operatorname{PGL}_2(q)$. We have $U=C_P(z)\le Z(P)$, a translation group of order $q$ in $L$. Also $P/U$ is abelian and $X$ acts freely on its nonidentity members.
* For each involution $j\in H$ different from $z$, we have
$$
                         Z(C_G(j))\cap L=1 .
\tag{2}
$$

For the semidihedral input the last assertion follows from [sd-confine.md §1](sd-confine.md). Indeed conjugate the ordered pair to $z,y$. The only involution in $L$ is $z$ and the only one in $Z(C_G(y))$ is $y$. The odd intersection lies in $A_y\cap T_z=1$ by the torus centralizer inside $L$.

We prove $G\cong\operatorname{PSU}_3(q)$. Compare [the unitary recognition target in the reference development](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Permutation/UnitaryThreeRecognition/Main.lean). The present proof uses the specified involution centralizer and gives the same construction for $d=1$ and $d=3$.

## 1. Circles and regularity

Use left actions. The stabilizer in $H$ of $\infty$ is $UX$ since $X$ centralizes $z$. Thus the $H$-orbit of $\infty$ is the rational projective line of size $q+1$, with $U$ acting by translations and $X$ by the field multipliers. Let $0$ on that line be the second point fixed by $X$. Identify $\Omega\setminus\{\infty\}$ with $P$ by $g\mapsto g0$. The fixed set of $z$ is precisely this projective line, since $C_P(z)=U$.

Call the fixed set of any involution a circle. Each pair of distinct points is in exactly one circle, since the two-point stabilizer is conjugate to $X$ with its unique involution. Circles through $\infty$ are exactly the sets consisting of $\infty$ and one coset of $U$, by translation. The circle of $z$ will be denoted by $\Delta$.

An element fixing three distinct points belongs to the center of the involution centralizer for their circle. Indeed take the first two points to $\infty,0$. Their stabilizer $X$ acts freely on the nonzero cosets of $U$, so any nonidentity member fixing a third point must fix a nonzero point of $U$. Its multiplier on $U$ is therefore one, placing it in $Z$. In particular every nonidentity element of $Z$ fixes exactly $\Delta$ and has centralizer $H$ because it has that fixed set and the involution for a circle is unique.

The group $L$ acts regularly on $\Omega\setminus\Delta$. If $1\ne g\in L$ fixes an outside point, then it fixes the whole $Z$-orbit of that point since $Z$ centralizes $L$. The orbit has size $(q+1)/d\ge3$ by freeness. Thus $g\in Z(C_G(j))$ for some involution $j$ fixing that orbit. Since $z$ centralizes $g$, it preserves the fixed set of $g$, which by the preceding paragraph is the circle of $j$. Hence $j\in H$, and $j\ne z$ since the orbit is outside $\Delta$. This contradicts (2). As $|L|=q(q^2-1)=|\Omega\setminus\Delta|$, regularity follows.

## 2. Coordinates off the circle

Put $F=\mathbf F_q$ and $K=\mathbf F_{q^2}$, with bar the $q$-power map and $N(v)=v\bar v$. The outside points can be labeled by
$$
            (x,y)\in K^2,\qquad x\bar y-\bar x y=2\lambda ,
           \quad 0\ne\lambda\in K,\quad\bar\lambda=-\lambda ,
\tag{3}
$$
so that $L$ acts on columns by its ordinary rational matrices and $Z$ acts by scalars of norm one.

Here are the details. Label an outside base point by an ordered pair forming an $F$-basis of $K$ and extend by $L$. This gives (3) because the determinant-one rational matrices act regularly on the pairs with the same nonzero alternating determinant. Permutations commuting with $L$ are exactly the simultaneous applications to both entries of $F$-linear maps on $K$ of determinant one. These maps act regularly and any commuting permutation is determined by its value at one point. Thus $Z$ acts by such maps. A generator of $Z$ has order $(q+1)/d>2$, so it has irreducible quadratic minimal polynomial, since its order divides $q+1$ and its two eigenvalues are reciprocal. The algebra it generates is the field of order $q^2$ by the two-dimensional linear calculation. Choose the basis identification with this field, so these maps act by scalars of norm one. This is just a possible change of the initial pair and the nonzero alternating constant in (3).

Every $h\in H$ acts on $\Delta$ by a matrix $A\in\operatorname{GL}_2(F)$ modulo scalars and on (3) by
$$
                    \binom{x}{y}\longmapsto c A\binom{x}{y},
                               \qquad N(c)\det A=1 .
\tag{4}
$$
Indeed conjugation on $L$ is by $A$ in the rational coordinates of [sd-models.md §1](sd-models.md). Multiply $A$ by a scalar of the required norm to get one action on (3) inducing that conjugation. The discrepancy commutes with $L$ and with $Z$, so is an $F$-linear map commuting with the generator just used, hence another scalar. The determinant condition follows from (3).

Write
$$
             x=(m+\lambda/N(y))y,\qquad y\in K^\times,\quad m\in F .
$$
The translations $u_b\in U$ add $b$ to $m$. The subgroup $X$ acts by
$$
               y\longmapsto c y,\qquad m\longmapsto m/N(c)
                              \qquad(c\in T\le K^\times).
\tag{5}
$$
Its action on $y$ is faithful by (4) and faithfulness on $\Omega$. Thus $T$ has index $d$ and contains $F^\times$ since $d\mid q+1$. The matrix
$$
                    w=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\in L
$$
interchanges $\infty,0$ on $\Delta$ and sends $y$ to $x$ on (3). Its square is $z$.

Every involution $j\in H$ other than $z$ has circle disjoint from $\Delta$. To see this, its lift to the full plane isometry group is the unique involution over it, by the odd scalar kernel. It has two distinct eigenvalues $1,-1$ with nondegenerate mutually orthogonal eigenlines. In rational projective coordinates its image has no rational fixed point. In fact the rational lines in the coordinates of [sd-models.md §1](sd-models.md) are precisely the isotropic lines for the Hermitian plane with Gram matrix a nonzero trace-zero multiple of the alternating matrix. Thus its outside fixed points in (4) lie on the unique eigenspace for eigenvalue one, a line of slope $x/y\in K\setminus F$. Equation (3) says that the circle is of the form
$$
                              m=m_0,\qquad N(y)=n
\tag{6}
$$
for $m_0\in F$, $n\in F^\times$. All these possibilities occur. Indeed the noncentral involutions of $H$ are one class with centralizer the diagonal unitary matrices modulo $C_d$, of order $(q+1)^2/d$. This follows by choosing orthonormal eigenbases and using uniqueness of the lift. There are $q(q-1)$ of them, the number of choices in (6). The circles are distinct by pair uniqueness.

## 3. Recovering the addition on the quotient

The group $M=P/U$ is the additive group of a copy of $K$, with $X$ acting by scalars. For any nontrivial invariant subgroup of order $p^j$, freeness implies $(q^2-1)/d\mid p^j-1$, forcing $j=2f$ by the common divisor calculation of [sd-action.md §2](sd-action.md). Thus $M$ is elementary abelian by taking the subgroup killed by $p$, and the action is irreducible. The algebra generated by a generator of $X$ is a field acting in dimension one. Indeed any nonzero member has invariant kernel and image and so is invertible, with inverse given by a power. Any one-dimensional span over this field is invariant, proving the claim.

Since the $U$-orbits on (3) are parametrized by $y$, this gives a bijection
$$
                 f:K\longrightarrow K,\qquad f(0)=0,
                 \qquad f(c y)=\beta(c)f(y)\quad(c\in T)
\tag{7}
$$
where $f(y)$ is the $M$-coordinate and $\beta$ is an isomorphism onto the scalar image of $X$. The label $y=0$ in (7) is reserved for the coset $U$. In particular $f$ preserves the family of $F$-lines through zero, since $\beta(F^\times)=F^\times$, and $f(-y)=-f(y)$.

For $n\in F^\times$ set $D_n=\{f(y):N(y)=n\}$. These $q+1$ points are centrally symmetric about zero. For any $a\in D_n$, translate a circle (6) by an element of $P$ taking its point over $a$ to the actual point $0$ of $\Delta$. Its projection to $M$ is $D_n-a$. The translated circle contains $0$ and avoids $\infty$. Applying $w^{-1}$ takes it to a circle through $\infty$ avoiding $0$, hence a vertical fiber $y=y_0\ne0$ together with $\infty$. The projection of this fiber after applying $w$ gives
$$
                 D_n-a=\{0\}\ \cup\ f(\mathcal L_{y_0}),
     \qquad
       \mathcal L_{y_0}=
          \{(m+\lambda/N(y_0))y_0:m\in F\}.
\tag{8}
$$
The sets $\mathcal L_{y_0}$ are the affine $F$-lines in $K$ avoiding zero. They are distinct, since equality would first give $y_0'=c y_0$ for $c\in F^\times$, and the offset normal to that direction then gives $1/c=1$. Their count $q^2-1$ is the number of such lines.

Also every one of these lines occurs in (8). There are $q^2-1$ pairs $(n,a)$ and the translates on the left are distinct. If two agree, the common set is symmetric about both $-a$ and $-a'$, hence invariant under translation by $2(a-a')$. Since its size $q+1$ is prime to $p$ this forces $a=a'$, then $n=n'$.

No three members of $D_n$ are collinear. After translating any one to zero, this follows from (8) since $f$ preserves lines through zero and a line avoiding zero meets any one of them at most once.

## 4. The tangent calculation

For completeness, any $q+1$ points in the projective plane over $F$ with no three collinear lie on a nonsingular conic when $q$ is odd. Each point $A$ has exactly one tangent, the line meeting the set only there, since the other $q$ lines through it are secants. Choose a nonzero linear form $\tau_A$ cutting out the tangent and choose a representative vector for each point.

For any three distinct points $A,B,C$ take their representative vectors as basis. The $q-2$ remaining points have nonzero coordinates $(x,y,z')$ in this basis. Their ratios $y/z'$ exhaust $F^\times$ except the tangent ratio $-\tau_A(C)/\tau_A(B)$, by counting the lines through $A$. The product of all nonzero field elements is $-1$, so the product of these $q-2$ ratios is $\tau_A(B)/\tau_A(C)$. Multiplying the three analogous identities yields
$$
            \tau_A(B)\tau_B(C)\tau_C(A)
                 =\tau_A(C)\tau_C(B)\tau_B(A).
$$
Rescale the forms to have $\tau_A(B)=\tau_B(A)$ for all pairs, first enforcing this at one point and then using the displayed identity. The symmetric bilinear form whose values on the three basis vectors are these tangent evaluations has nonzero determinant, twice the product of its three off-diagonal entries. By symmetry its evaluation against any other point agrees on the basis with that point's tangent form, hence the point is isotropic. This proves the conic assertion.

Apply this to $D_n$ in the affine plane $K$ over $F$. In the affine quadratic equation its linear term must vanish by symmetry under negation and noncollinearity. Its quadratic part $Q$ is invariant under a norm-one scalar $\gamma$ of order $(q+1)/d>2$. Indeed the image of $Z$ by (7) gives such a scalar preserving $D_n$. Therefore the homogeneous quadratic $Q(\gamma v)-Q(v)$ vanishes on more than two directions, since each line meets $D_n$ in at most two points. It vanishes identically. Over $K$ expand the form in $v^2,v\bar v,\bar v^2$, using the two independent linear coordinates $v,\bar v$ on extension of scalars. Since $\gamma^2\ne1$ and $N(\gamma)=1$, only the norm term remains. Nonsingularity and the size $q+1$ now give
$$
                          D_n=\{v:N(v)=c_n\}
                             \quad(c_n\in F^\times).
\tag{9}
$$

Inversion $v\mapsto1/v$ takes a norm circle through zero with zero removed to an affine line avoiding zero. Indeed $N(v+a)=N(a)$ gives $1+a/v+\bar a/\bar v=0$ after division by $N(v)$. By (8)–(9), the bijection $g(y)=1/f(y)$ for $y\ne0$, with $g(0)=0$, therefore takes every affine line to an affine line. This includes the lines through zero by (7). It is additive. For linearly independent vectors use preservation of parallels and the parallelogram construction. For dependent nonzero vectors add a third vector outside their common line and apply that construction twice, using also $g(-v)=-g(v)$.

Finally $g(cy)=\beta(c)^{-1}g(y)$ for $c\in T$. Thus $g$ conjugates multiplication by each such $c$ to a scalar multiplication. The ring generated by $T$ in $K$ is the entire field, since it contains $F$ and has more than $q-1$ nonzero elements. Additivity of $g$ makes the same conjugation assertion true for all field multipliers. Hence $g(y)=g(1)\sigma(y)$ for a field automorphism $\sigma$, by evaluating the conjugated multipliers at $g(1)$. We can therefore use
$$
                                  Y=1/y
\tag{10}
$$
as the **additive** coordinate on $M$, including $Y=0$ for $U$. Indeed $f(y)=g(1)^{-1}\sigma(1/y)$ differs from this coordinate by an additive isomorphism.

## 5. The central coordinate

Each coset $Y$ has a unique representative $s(Y)\in P$ inverted by $z$. For any lift $g$ one has $g^z=g^{-1}u$ with $u\in U$, and multiplication by the unique square root of $u^{-1}$ in the central group $U$ gives the representative. Thus
$$
 s(Y)s(Y')=s(Y+Y')u_{b(Y,Y')},
$$
where $b$ is alternating and biadditive. Indeed $P'\le U\le Z(P)$, so commutators are bilinear on $P/U$. Applying $z$ to a product shows that the correction in the opposite order is its negative. Therefore the correction is half the commutator, and the diagonal correction vanishes by oddness.

Write $\rho(Y)$ for the $m$-coordinate of $s(Y)0$ and put $\rho(0)=0$. For $Y\ne0$ the point $s(Y)u_v 0$ has $m=v+\rho(Y)$ by centrality. On $Y=0$ use $m=v$ in the rational line $\Delta$. The permutation $z$ negates $Y$ and preserves $m$, so $\rho(-Y)=\rho(Y)$. In these coordinates $w$ sends an outside point to
$$
                  Y'=\frac{Y}{m+\lambda N(Y)},\qquad
                  m'=\frac{-m}{N(m+\lambda N(Y))} .
\tag{11}
$$
This follows by sending $(x,y)$ to $(-y,x)$.

Take nonzero $Y,Y'$ with $N(Y)=N(Y')$, and take their points on the circle with $m=0$ in (6). Translate by the inverse in $P$ of the point over $Y$. The point over $Y'$ goes to
$$
        r=Y'-Y,\qquad
        m_r=\rho(Y)-\rho(Y')-b(Y,Y')+\rho(r).
$$
As $Y'$ varies with $Y'\ne Y$, these points lie on a circle through $0$ avoiding $\infty$. Thus (11) sends them all to one vertical fiber, so $m_r+\lambda N(r)=C r$ for a fixed scalar $C$. Subtracting the conjugate identity gives
$$
                 C r-\bar C\bar r=2\lambda N(r)
                        =-2\lambda(r\bar Y+\bar r Y).
$$
The $q$ possible $r$ span $K$ over $F$ because a norm equation on a line has at most two roots. Thus $C=-2\lambda\bar Y$. Substituting back gives
$$
      \rho(Y)-\rho(Y')+\rho(Y'-Y)
                   = b(Y,Y')+\lambda(Y\bar Y'-\bar Y Y').
\tag{12}
$$
Exchange $Y,Y'$ and add. The right side cancels and $\rho$ is even, so $\rho(Y'-Y)=0$. Every nonzero difference occurs by choosing $Y'=-Y$. This proves $\rho=0$.

For fixed $Y\ne0$ the vectors $Y'$ of the same norm span $K$ over $\mathbf F_p$. Their span is stable under the norm-one group of order $q+1$, whose generated subfield must be all of $K$ since any proper subfield has size at most $q$. Equation (12), also true for $Y'=Y$, and biadditivity now prove the exact law
$$
         (Y,v)(Y',v')=(Y+Y',\ v+v'-\lambda(Y\bar Y'-\bar Y Y')).
\tag{13}
$$
In particular the calculation also rules out an abelian $P$.

## 6. The matrices

Put $\kappa=1/(2\lambda)$. Use the Hermitian matrix
$$
          J=\begin{pmatrix}0&0&\kappa\\0&1&0\\-\kappa&0&0\end{pmatrix}.
$$
The isotropic lines are $\infty=\langle(1,0,0)\rangle$ and the lines represented by
$$
                        (v+\lambda N(Y),\,Y,\,1)^{\mathsf T},
                                      \qquad v\in F,\quad Y\in K .
$$
Indeed the line with last coordinate zero is unique, and with that coordinate one the isotropy equation fixes the trace-zero part of the first entry. In these coordinates translations by $(A,b)$ in (13) and the permutation $w$ are induced by
$$
       \begin{pmatrix}1&2\lambda\bar A&b+\lambda N(A)\\0&1&A\\0&0&1\end{pmatrix},
              \qquad
       \begin{pmatrix}0&0&-1\\0&1&0\\1&0&0\end{pmatrix}
$$
respectively, by expansion of (13) and (11). On $\Delta$ the second matrix acts by $v\mapsto-1/v$ with the usual interchange of $0,\infty$. Both matrices have determinant one and preserve $J$ by multiplication.

The group generated by $P,w$ contains $P$ and the Sylow subgroup at $0$, hence every conjugate of $P$ by its regular action on the other points. Simplicity gives all of $G$. Thus $G$ is contained in the permutation image of the special unitary group. That image has order at most $|\operatorname{PSU}_3(q)|=|G|$ by [sd-models.md §1](sd-models.md), since all scalar matrices act trivially. Equality proves the required isomorphism. Changing $J$ to the stated Hermitian form is accomplished by the finite orthogonal basis construction there.

The tangent proof involves only $q+1$ points and linear forms over the known field. All actions, circle projections, conjugations and choices of coordinates use finite searches over the table and the quadratic field of size $q^2$. In particular, no classification of unital designs, ovals or doubly transitive groups is required.
