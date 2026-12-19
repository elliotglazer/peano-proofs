# From the three Bender models to the indexed output

The input is a nonabelian simple group table $X$ of size $n$ and an explicit isomorphism to **any one** of the three finite groups in [Models.lean, lines 37–54](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderSuzuki/SE/Models.lean#L37-L54). We construct the actual witness $w$ of [§3, tags 1 and 2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L446-L495). We also show that every strongly embedded subgroup of $X$ is solvable and is the normalizer of a Sylow 2-subgroup. This second assertion supplies the inductive information in [the reduction](reduction.md).

| Input model | Parameter | Output tag | Index in the v2 convention | Degree of the doubly transitive action |
|---|---|---|---|---|
| $\mathrm{PSL}_2(q)$ | $q=4$ | 1 | $5$ | $q+1$ |
| $\mathrm{PSL}_2(q)$ | $q=2^k,\ k\ge3$ | 2 | $(0,1,2,k)$ | $q+1$ |
| $\mathrm{PSU}_3(q)$ | $q=2^k,\ k\ge2$ | 2 | $(1,2,2,k)$ | $q^3+1$ |
| $\mathrm{Sz}(q)$ | $q=2^{2m+1},\ m\ge1$ | 2 | $(13,0,2,2m+1)$ | $q^2+1$ |

The Lie output in each applicable row is $H'/Z(H')$, where $H$ is the fixed matrix group computed in the paper. In particular specifying a familiar matrix group name would leave a proof obligation. All actions below are left actions on **column** lines, with composition $uv(x)=u(v(x))$.

## 1. Two reusable arguments

**Central quotient.** Suppose $S\le Z(H)$ and $H/S$ is nonabelian simple. Then $H/S$ is perfect with trivial center. Thus $H'S=H$, and $Z(H')=H'\cap S$. Indeed any element of $Z(H')$ commutes with $S$ and therefore with all of $H$, so its image in $H/S$ is trivial. The reverse inclusion uses centrality of $S$. Consequently

$$
H'/Z(H')\longrightarrow H/S,\qquad h Z(H')\longmapsto h S
$$

is an isomorphism. To invert it on a coset, scan $H'$ for the least representative mapping to the given coset. This also works if $S=1$. Only the simplicity of the supplied input is used. The same maneuver occurs for a different purpose in [§5 of v2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L998-L1002).

**Recovering the point stabilizer.** Suppose the model has a transitive action with point stabilizer $B$ containing a normal 2-subgroup $U\ne1$ which acts regularly on the other points, and $B/U$ is abelian of odd order. Then $[X:B]=|U|+1$ is odd, so $U$ is Sylow. The unique common fixed point of $U$ gives $N_X(U)=B$. Also $B$ is solvable, since a finite 2-group has a nontrivial center whenever it is nontrivial and one may successively divide by centers. The point action is doubly transitive, hence $B$ is maximal. Indeed any subgroup properly containing $B$ sends the base point to another point and is then transitive by $B$'s action there. Containing the full point stabilizer, that subgroup is $X$ by orbit counting.

If $M$ is strongly embedded, $M$ contains a Sylow 2-subgroup $P$ of $X$ and $N_X(P)\le M$, as proved in [the reduction](reduction.md). Conjugate $P$ to $U$. Maximality forces the same conjugate of $M$ to equal $B$. This proves the desired Borel property. It also identifies the action of $X$ on the cosets of $M$ with the displayed action, by taking a coset to the translate of the associated point.

## 2. Field and equation conventions

For a supplied finite field of size $2^s$, transport entries to the chosen field table of that size by a field isomorphism. This can be done by a scan of all bijections. Here is a finite existence argument. Both fields have characteristic two and each splits $T^{2^s}-T$ into all its linear factors, by Lagrange's theorem for the nonzero entries. Starting on the prime fields, pick an as yet unmapped field element and find its monic minimal polynomial over the current subfield by a search in degrees at most $2^s$. Existence follows already from $T^{2^s}-T$. Polynomial division proves irreducibility and divisibility into that split polynomial. The transported polynomial has a root in the other field, since it divides the same split polynomial there. Evaluation at this root extends the embedding of the generated subfield by the power basis and division with remainder. Each extension strictly enlarges the domain until it is full. Equal sizes then give a bijection. Searches here are on field tables, coefficient lists and partial function tables of bounded size.

For the type $A$ carrier the signed adjacent letters are elementary matrices, and all integral charts have determinant one. Over every field the adjacent matrices generate the special linear group in dimensions two and three. Commuting consecutive shears yields the nonadjacent shears in dimension three. In a coordinate plane
$w(s)=x_{12}(s)x_{21}(-1/s)x_{12}(s)$
acts by the two rows $(0,s),(-1/s,0)$. Thus $w(1)$ permits a signed swap and $w(s)w(-1)$ gives reciprocal scalings. Row elimination followed by those determinant-one scalings proves generation. The integral word equations therefore cut out exactly $\mathrm{SL}$ on these field points. They include determinant one, and every specialized word satisfies them. This uses the [integral convention for the classical families](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4139-L4197) before reduction.

## 3. Linear case

Entrywise $q$-power fixes precisely the matrices over the field of $q$ elements. Thus $H=\mathrm{SL}_2(q)$. Its center is trivial, since commuting with both elementary shears of parameter one forces a scalar, and the equation $s^2=1$ in characteristic two forces $s=1$. Hence the source projective group is $H$. Use §1 for $k\ge3$. No omitted $A_1$ index occurs because $q\ge8$ is even.

Act on the $q+1$ column lines of dimension two. The stabilizer of $\langle e_0\rangle$ comprises the upper triangular matrices, with normal subgroup $U$ of unitriangular matrices of order $q$, acting by addition on the vectors $(a,1)^t$. The diagonal quotient is the multiplicative group of the field. A coordinate swap moves the base point, so the action is transitive. This gives the point stabilizer assertion and $q\le n$.

At $q=4$ the [index table omits $(1,4)$](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4146-L4152). The action just constructed is nontrivial, hence faithful by simplicity. Permutation sign restricts trivially since $X$ is perfect. The image has order $(4+1)4(4-1)=60=5!/2$, hence is exactly the five-letter alternating group. Number the five lines and use the permutations themselves for $w$. This avoids the general recognition of all simple groups of order sixty used in [Catalog.lean](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/StronglyEmbedded/Catalog.lean#L25-L87).

## 4. Unitary case

Let $E$ be the source field of size $q^2$ with fixed field $F$ of size $q$. Its involution is $x\mapsto\bar x=x^q$. Indeed the latter fixes $F$ and cannot fix more than $q$ roots of $T^q-T$. Any element outside $F$ has degree two, and both the given involution and $q$-power must send it to the other root of its quadratic polynomial. This proves equality on all of $E$ without choosing an unrelated conjugation.

Let $J$ denote the three-by-three antidiagonal matrix of ones. The type $\vphantom{A}{}^2A_2$ graph signs disappear in characteristic two, and the fixed equation $g=J(\bar g^{-1})^tJ^{-1}$ is equivalent to $\bar g^t Jg=J$. Thus $H$ is exactly the special unitary group of the supplied source form after field transport. Its [projective image in the source](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderSuzuki/MatrixGroups/Unitary.lean) is $H/S$ for the scalar matrices $S$ in $H$. Apply §1. The catalogue uses the smaller parameter $q$, and the condition $q\ge3$ holds.

The isotropic lines are $\langle e_0\rangle$ and the lines of vectors $(b,a,1)^t$ satisfying
$$b+\bar b=\bar a a.$$
If the last coordinate vanishes the norm of the middle entry is zero, giving only the base line. The trace $b\mapsto b+\bar b$ has kernel $F$, image in $F$ and $q$ image elements. Thus each $a\in E$ allows $q$ values of $b$.

The unitriangular matrices and the diagonal matrices in $H$ are respectively
$$
U(a,b)=\begin{pmatrix}
1&\bar a&b\\0&1&a\\0&0&1
\end{pmatrix},\quad b+\bar b=\bar a a,
\qquad
T(d)=\mathrm{diag}(d,\bar d/d,1/\bar d),\quad d\in E^\times.
$$
These descriptions follow by pairing columns with $J$ and imposing determinant one. The stabilizer of the base line preserves its perpendicular plane $\langle e_0,e_1\rangle$, hence is upper triangular. Its diagonal is of the stated form and division by that diagonal gives $U(a,b)$. All such matrices preserve the form. The antidiagonal $J$ interchanges the two end lines, has determinant one, and $U(a,b)$ takes the last line to the displayed line labelled by $(a,b)$. Thus in the projective image the root subgroup acts regularly on the $q^3$ other lines and intersects the scalars trivially. The quotient of the stabilizer by the root subgroup is an image of $E^\times$, abelian of odd order. Apply §1 and obtain $q\le n$.

## 5. Suzuki case by four minors

We give a direct comparison, without assuming a separate presentation theorem for the Suzuki group. Let $F$ have $q=2^{2m+1}$ elements with $m\ge1$, write $\theta=2^{m+1}$ and $\rho=2^m$. On $F$ we have
$$
(z^\theta)^\theta=z^2,\qquad (z^\theta)^\rho=z.
$$
Use the catalogue's [integral symplectic carrier and fixed equations](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4299-L4349), with [the C2 coefficient table](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-isigma1/lie/half/half-certificate.json). Reorder the old coordinates as $0,1,3,2$. The alternating form has the antidiagonal matrix $J$ of ones, and the ordered pairs $(01,03,23,12)$ become
$$
P=(01,02,13,23).
$$
Here the order of the pairs also changes by the same coordinate permutation, and reversing a pair has no effect in characteristic two. For $g^tJg=J$, form the four-by-four matrix $\Lambda(g)$ whose $ij$ entry is the minor with row pair $P_i$ and column pair $P_j$. In these coordinates the catalogue group is
$$
H=\{g\in\mathrm{Sp}_4(F)\mid \Lambda(g)=g^{[\theta]}\}.
$$
Brackets denote entrywise powering.

For completeness, multiplicativity of this minor rule follows directly on the exterior square. The functional pairing two vectors by $J$ has kernel spanned by the four selected wedges and $e_0\wedge e_3+e_1\wedge e_2$. The latter vector is invariant, by $gJg^t=J$. The induced action on the kernel modulo that vector is precisely $\Lambda(g)$. This proves closure under composition and inversion.

### 5.1. The source generators satisfy the fixed equation

The [source generator matrices](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/ThirdParty/QiuzhenCFSG/BenderSuzuki/MatrixGroups/Suzuki.lean) are $J$,
$$
D(x)=\mathrm{diag}(x^{1+\rho},x^\rho,x^{-\rho},x^{-1-\rho})\quad (x\ne0)
$$
and
$$
U(a,b)=\begin{pmatrix}
1&a&b&N\\
0&1&a^\theta&c\\
0&0&1&a\\
0&0&0&1
\end{pmatrix},\quad
c=a^{1+\theta}+b,\qquad
N=a^{2+\theta}+ab+b^\theta .
$$
For $J$ the four pairs reverse, giving $\Lambda(J)=J$. For $D(x)$, the first two diagonal minors are $x^{1+2\rho}$ and $x$, the other two their reciprocals in reverse order. These are exactly the required powers. Both matrices preserve $J$. For $U(a,b)$ the symplectic pairing equations follow from $c=b+a a^\theta$. Its minor matrix is
$$
\begin{pmatrix}
1&a^\theta&ac+N&bc+a^\theta N\\
0&1&a^2&ab+N\\
0&0&1&a^\theta\\
0&0&0&1
\end{pmatrix}.
$$
Here $ac+N=b^\theta$, $bc+a^\theta N=N^\theta$, and $ab+N=c^\theta$ by the two power identities. Thus the generated source subgroup $K$ lies in $H$.

### 5.2. The line stabilizer is already generated

If $g$ fixes the line $\infty=\langle e_0\rangle$, then column zero vanishes below its first entry, and the last row vanishes before the last entry since $g$ preserves $\infty^\perp$. Also $g_{21}^\theta$ is the minor on rows $13$ and columns $02$, hence zero. It follows that $g$ is upper triangular. Its diagonal is $(t,s,s^{-1},t^{-1})$ by the form. The first fixed minor forces $t s=t^\theta$. Consequently $x=t/s=t^{2-\theta}$ has $x^\rho=s$ and $x^{1+\rho}=t$. Divide by $D(x)$ to get a unitriangular element of $H$.

In a unitriangular element put $g_{01}=a$, $g_{02}=b$. The minor on rows $01$ and columns $02$ forces $g_{12}=a^\theta$. The form now forces $g_{23}=a$ and $g_{13}=b+a^{1+\theta}=c$. The minor on rows $02$ and columns $23$ gives $g_{03}=ab+c^\theta=N$. Hence $H_\infty$ is generated by the displayed diagonal and root matrices and lies in $K$. The kernel of its diagonal map consists precisely of the $q^2$ root matrices.

### 5.3. The orbit has no missing lines

Let $v,w$ be the first two columns of any $g\in H$ and write $d_{ij}=v_i w_j+v_j w_i$. The first column of the fixed equation and the orthogonality of those two columns give
$$
(d_{01},d_{02},d_{13},d_{23})=(v_0^\theta,v_1^\theta,v_2^\theta,v_3^\theta),\qquad d_{03}=d_{12}.
$$
If $v_3=0$, the equations $v_2w_3=0$ and $v_1w_3=v_2^\theta$ force $v_2=0$. If now $v_1\ne0$, then $w_3=0$, hence $v_1w_2=d_{12}=d_{03}=0$, contradicting $d_{02}=v_1^\theta$. The line is therefore $\infty$.

Otherwise replace $(v,w)$ by $(\lambda v,\lambda^{\theta-1} w)$ with $\lambda=v_3^{-1}$, and add a multiple of $v$ to $w$ to kill $w_3$. These substitutions preserve the displayed equations. Write $v=(u,c,a,1)^t$. We obtain
$$
w_2=1,\qquad w_1=a^\theta,\qquad w_0=c+a^{1+\theta},\qquad
u=c^\theta+a(c+a^{1+\theta}).
$$
Take $b=c+a^{1+\theta}$. The last expression is $N(a,b)$, so this line equals $U(a,b)J\infty$. All $q^2$ such lines are distinct by reading $a,c$ from the normalized vector. Thus $K$ is transitive on the full $H$-orbit, and contains $H_\infty$. For each $g\in H$ choose $k\in K$ with $k\infty=g\infty$. Then $k^{-1}g\in H_\infty\le K$, giving $H=K$.

The root kernel is regular on the other $q^2$ points. The diagonal image is abelian of odd order $q-1$. Apply §1 to the stabilizer and then with $S=1$ to the simple group $H$. This proves the catalogue and Borel assertions and $q\le n$. The isomorphism from the source matrices to the original catalogue coordinates is conjugation by the permutation swapping coordinates $2,3$, composed with field transport.

## 6. Arithmetic cost and construction of the list

For linear and Suzuki models use field size $q$, and for the unitary model use $q^2$. The degree counts give $q\le n$ in every case, so the source exponents are at most $n$. This bound also follows before choosing an isomorphism by counting the displayed root subgroups, which inject into the projective models. All candidate fields can be tested by enumerating pairs of operations on at most $n^2$ labels. Matrices have at most 16 entries. There are at most $(n^2)^{16}$ candidate matrices per field, including the noninvertible ones. Products, powers, minors, center tests, cosets, word closure and derived subgroups can all be calculated on these bounded arrays. For closure start with the identity and the generators, and multiply by the generators until the set no longer grows. At most the size of the ambient carrier many strict growth steps occur. Positive words include inverses by finiteness. Counting the selected sets, proving the orbit calculations, and checking polynomial identities use bounded loops and ordinary arithmetic.

Order the target labels as in the verifier, identity first. Given a source isomorphism, for each $x\in X$ perform the field and coordinate conversions above, then for tag 2 take the inverse central-quotient map of §1. At $q=4$ in the linear case use the permutation from §3. Store the resulting target label as $w_x$. The constructions are isomorphisms, so the $n$ labels are distinct, the target has size $n$, and $w_{xy}=w_x w_y$. Pack the index and list with the [v2 codes](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L287-L357). The number of loops, including scans for omitted indices, is bounded by fixed primitive recursive functions of the supplied data. Use existential induction for traces of the primitive recursive operations. This proves the paper implication to the exact output without asserting any uniform ability to discover a model when recognition is missing.
