# Recovering the orthogonal geometry and the three families in dimension eight

This note supplies the automorphism input for [the orthogonal balance test](Orthogonal.md). It works with the actual simple quotient of the exterior-coordinate model, including triality. The result is a restriction on automorphisms. We will not need to exhibit an automorphism of order three or to classify its conjugates.

Let $k=\mathbf F_q$, $p=\operatorname{char} k$, and let $Q$ have polar form $B(v,w)=Q(v+w)-Q(v)-Q(w)$ nondegenerate on a space $M$ of dimension $n$. Use coordinates
$$
       Q=\sum_{i=1}^m a_i b_i+Q_W,\qquad
       n=2m+d,\qquad m\ge3,\qquad 0\le d=\dim W\le2 ,
$$
where $W$ is anisotropic, and $n$ is odd only in odd characteristic. We require $n\ge7$. We call a subspace singular when $Q$ vanishes identically on it. A point is a singular one-space and a plane is a singular two-space. Write $O(M)$ for the isometry group, $E=O(M)'$ and $S=E/Z(E)$, with $S$ simple as in the catalogue. We retain $O(D)$ for the odd core of a group $D$, as distinguished from $O(M)$ for a quadratic space.

**Geometry theorem.** Unless $n=8,m=4$, every automorphism of $S$ acts by a projective semilinear similitude of $Q$. At $n=8,m=4$ there is a homomorphism
$$
        \pi:\operatorname{Aut}(S)\longrightarrow \operatorname{Sym}(3)
                                                               \tag{1}
$$
given by permutation of the point family and the two families of maximal singular four-spaces. Its image contains the transposition fixing the point family. The preimage of the point stabilizer in this three-letter action consists of the projective semilinear similitudes. In either situation these similitudes act faithfully modulo scalars, with a well-defined cyclic field projection.

In particular, up to conjugating the ambient group and the four in $\operatorname{Aut}(S)$, **every four-group** acts by semilinear similitudes. Indeed its image in (1) has order at most two. If the image of (1) is intransitive it already fixes the point family, and otherwise we can move any fixed family of the four to that one. This deduction only uses the two assertions about the image, with no surjectivity assumption.

## 1. Basic operations and Sylow centres

We use the elementary reduction in [Orthogonal, §§1–2](../../B5/Orthogonal.md#1-the-elementary-calculation-on-a-quadratic-space). It identifies the indexed simple quotient with $S$ here, proves that $E$ is perfect, and supplies the transformations
$$
 t_e(z)v=v+B(e,v)z-B(z,v)e-Q(z)B(e,v)e
                   \qquad(e\ne0,\ Q(e)=0,\ z\perp e).           \tag{2}
$$
For the dimension-one anisotropic part in odd characteristic a common scaling of $Q$ and adjustment of a hyperbolic coordinate put it in the form used there. The elementary reduction uses the given isometry group. In more detail, the isometry group is transitive on hyperbolic pairs. To send the first singular vector to a prescribed basis vector, move a nonzero hyperbolic coordinate to the first position, scale it, clear the other paired coordinates, and clear the anisotropic part using (2). The remaining opposite coefficient is forced by the norm. With the first vector fixed, the analogous clearing operations on the partner reduce to the opposite basis vector. Iterating in perpendicular complements permits extension of prescribed independent singular vectors of a singular subspace to a hyperbolic frame. Equivalently, at each step choose a dual vector pairing trivially with the other prescribed vectors, and correct its norm by adding a multiple of the vector it pairs with. These observations justify the changes of bases below also in characteristic two.

For fixed $e$, the parameter in (2) adds and is taken modulo $k e$. Its kernel is exactly $ke$, by evaluation at a partner of $e$. The group
$$
             R_e=\{t_e(z):z\in e^\perp\}
$$
is abelian of order $q^{n-2}$. It is normalized by the stabilizer of $[e]$. The cited elementary reduction gives (2) for each coordinate direction and any perpendicular parameter, using the short operations for $W$ and the two-coordinate operations for the other hyperbolic pairs. All directions follow by normality in $O(M)$. Conversely those elementary generators have form (2), so the $R_e$ generate $E$.

For a singular plane $P=\langle e,z\rangle$ let
$$
             U_P=\{t_e(a z):a\in k\}.
$$
This is independent of the basis of $P$, since the rank-two part is a scalar multiple of $z B(e,-)-e B(z,-)$ and a change of basis multiplies by its determinant. A nonidentity member has image $P$ after subtracting identity. The centre of $E$ is scalar. Indeed an element centralizing $E$ preserves each $P$ by these operations, hence every singular point by intersections. A linear map fixing all singular points is scalar. Its scalars on independent perpendicular singular vectors agree by their sum. The graph of perpendicularity on singular points is connected since a nonperpendicular pair has a common perpendicular singular point. Singular vectors span, since for $w$ in a hyperbolic pair's perpendicular space and $B(e,f)=1$ the vector $e+w-Q(w)f$ is singular. This proves the assertion. Consequently central projection preserves the nonidentity unipotents with their distinguished representatives having eigenvalue one.

We show that the centres of Sylow $p$-subgroups of $S$ are exactly the images of the $U_P$. The number of points is one modulo $p$. For a chosen pair $e,f$, points not perpendicular to $e$ have representatives $f+w-Q(w)e$ with $w$ perpendicular to the pair. There are $q^{n-2}$ of these, and in the perpendicular hyperplane there are $[e]$ and $q$ points for each singular line of the residual space. Thus a point stabilizer contains a Sylow $p$-subgroup of $O(M)$. Its elements are products of $R_e$ and diagonal actions on the pair and the residual space, by regularity on the displayed representatives. We may take a Sylow subgroup of the form $R_e\rtimes P_0$, with $P_0$ Sylow on the residual space. Recursion at the next point $[e_2]$ gives a choice of $P_0$ fixing $e_2$ and containing all the residual transformations (2) into it.

Intersect this Sylow subgroup with the normal subgroup $E$, and then project to $S$. The result is Sylow, and it still contains $R_e$ and the residual transformations just specified. To see the latter directly, use (2) with $e=e_2$ and parameters perpendicular to the first hyperbolic pair. Projection is faithful on the Sylow subgroup. The action of $P_0$ on $R_e$ is its natural faithful action on $e^\perp/k e$. Therefore every central member lies in $R_e$. In the residual space the common fixed space of the transformations into $e_2$ is just $k e_2$. Indeed testing all parameters first forces the opposite coefficient to vanish and then all perpendicular coordinates to vanish by nondegeneracy. This uses that the further residual space has positive dimension. The full $P_0$ fixes $e_2$, so the centre is precisely $U_{\langle e,e_2\rangle}$. All singular planes occur by isometries. No assertion about an extra anisotropic reflection belonging to $E$ is required.

## 2. Two relations on the planes

Every automorphism of $S$ now acts on the planes, by its action on Sylow centres. Define two invariant relations on distinct planes.

* $P\sim R$ if a product of a nonidentity member of $U_P$ and a nonidentity member of $U_R$ belongs to one of the sets $U_T^\#$.
* $P\perp_c R$ if the two groups commute.

They have the following concrete descriptions,
$$
 \begin{aligned}
 P\sim R &\iff \dim(P\cap R)=1\quad\text{and}\quad P+R
                                    \text{ is singular},\\
 P\perp_c R &\iff P\cap R\ne0\quad\text{or}\quad P\perp R .
 \end{aligned}                                                   \tag{3}
$$
When $P,R$ meet in $[e]$ the groups lie in the abelian $R_e$. The product has parameter $a z+b w$ for bases $e,z$ and $e,w$, with $ab\ne0$. If $B(z,w)=0$ this yields a nonzero singular parameter. Otherwise the parameter is nonsingular and the image after subtracting identity contains a nonsingular vector, excluding $U_T^\#$. For disjoint $P,R$ let $A,D$ be the two rank-two differences from identity. The kernel of $A+D+AD$ is exactly $\ker A\cap\ker D$, since the projection to $R$ first gives $Dv=0$. Its codimension is four by nondegeneracy. Commutation in this case is equivalent to $AD=DA=0$, by the disjoint images. This gives exactly perpendicularity. Throughout these tests the matrices have a common fixed subspace of positive dimension from $(P+R)^\perp$, ruling out any scalar correction in projective equality.

In rank $m=3$ no disjoint planes are perpendicular, so (3) determines whether planes meet. In larger rank the only ambiguity arises for commuting, nonadjacent planes. Count their common neighbours under $\sim$.

1. If $P=\langle e,v\rangle$ and $R=\langle e,w\rangle$ meet without being perpendicular then $B(v,w)\ne0$. A common neighbour must pass through $[e]$, since points off $[e]$ in the two planes are never perpendicular to each other. Its other direction is any singular point of the space of dimension $n-4$ and rank $m-2$ obtained by removing a pair containing $e$ and the pair $v,w$. Thus the number is the number of singular points of that residual space.
2. If $P,R$ are disjoint and perpendicular the common neighbours join one point of each. The number is $(q+1)^2$.

The first number equals the second only for $n=8,m=4$. Indeed a split four-space has $(q+1)^2$ points by the point count in §1, and every residual space here contains such a four-space. If it is larger, there is a singular vector outside it, by adjoining a vector $w$ from the complement to a pair in the four-space as in §1.

Whenever meeting is determined, the largest cliques for the relation of meeting are the full sets of singular planes through one point. To check this, start with two planes meeting in $[e]$. If a third meets both away from $[e]$, it lies in their three-space and their sum is singular. A plane through $[e]$ meeting that third one must also be in the three-space, as must every plane meeting the first two away from $[e]$. There are $q^2+q+1$ planes in such a three-space. The number of planes through one point equals the number of singular points of the residual space of rank $m-1\ge2$, at least $(q+1)^2$. Thus the point family and point-plane incidence are intrinsic.

## 3. The three families in a split eight-space

Assume $n=8,m=4$. We claim that the largest cliques for $\perp_c$ have size
$$
                         (q^2+1)(q^2+q+1),                      \tag{4}
$$
and are of the following forms,
$$
 \mathcal P(x)=\{P:x\subset P\},\qquad
 \mathcal M(D)=\{P:P\subset D\}
$$
for a singular point $x$ or a maximal singular four-space $D$. The first size is the number of points of a split six-space, by two applications of the count in §1. The second counts two-subspaces of a four-space by ordered bases.

If all planes in a commuting clique are mutually perpendicular, their sum is singular and they lie in one such $D$. Otherwise the clique contains $P,R$ meeting in a point $x$ with $P+R$ nonsingular in the sense that $Q$ does not vanish identically there. In $x^\perp/x$ their directions span a hyperbolic pair. Every further plane $T$ of the clique not through $x$ is perpendicular to both. Indeed, if it meets one away from $x$ it cannot be perpendicular to the other, and meeting both away from $x$ is impossible. Thus $T$ projects to a singular plane $\bar T$ in the split four-space $H$ perpendicular to the hyperbolic pair in $x^\perp/x$. Moreover $T$ is perpendicular to every plane of the clique through $x$. This holds even if it meets one, since then the other generating vector of that plane can be taken in $x$.

If any such $T$ exists, fix it. All the through-$x$ directions therefore lie in the perpendicular to $\bar T$ in $x^\perp/x$. This is the hyperbolic pair plus $\bar T$, since $\bar T^\perp\cap H=\bar T$. Its singular points form two projective planes meeting in a projective line, a total of $2q^2+q+1$ points. The projected planes from all members not through $x$ must meet each other when distinct. Indeed if disjoint their lifts are disjoint, so must be perpendicular, impossible for two disjoint singular planes of $H$. In the split four-space $H$ at most two distinct singular planes can pairwise meet. Two meeting in a line leave no third through that line by the split two-dimensional quotient, and meeting both elsewhere would give a singular three-space. Each projected plane has $q^2$ lifts disjoint from $x$, the graphs of linear maps to $x$. Thus the mixed clique has size at most
$$
                4q^2+q+1<(q^2+1)(q^2+q+1)\qquad(q\ge2).
$$
This proves the claim.

Join two distinct largest cliques when their intersection has exactly one member. Two point cliques are joined precisely when their points are perpendicular. A point clique and a four-space clique have intersection empty or of size $q^2+q+1$. Two four-space cliques are joined precisely when the four-spaces meet in dimension two. This last graph has two connected components, the two families of maximal singular four-spaces.

Here are details of the parity assertion in that description. Relative to a fixed maximal singular $D$, color a maximal singular $D'$ by the parity of $\dim(D\cap D')$. Two four-spaces meeting in a three-space $I$ have opposite colors. Indeed in the split plane $I^\perp/I$ their two lines are exactly its two singular lines. With $b=\dim(D\cap I)$ we have $\dim(D\cap I^\perp)=1+b$ since $D=D^\perp$. It projects to exactly one of these lines, giving intersection dimensions $b$ and $b+1$. Any two maximal singular spaces meeting in dimension $a$ can be joined by $4-a$ successive exchanges through a three-space. In the quotient by the intersection inside its perpendicular, the two complementary singular subspaces have dual bases for the polar pairing, and one changes the corresponding basis lines one at a time. Hence the two colors agree precisely for even intersection dimension. Allowing changes two at a time connects each color using intersections of dimension two. Both colors occur, for instance by interchanging one hyperbolic pair. The point graph is connected by §1, so the full graph on largest cliques has exactly three connected components. These give (1), with the swap of one hyperbolic pair giving the required transposition through conjugation by an isometry.

The following two tests will be useful. If an automorphism fixes two planes meeting in a point and not perpendicular, the only largest clique containing both is the point clique of their intersection. Hence such an automorphism cannot cycle the three families. Also, an automorphism fixing all planes of a singular three-space cannot cycle them. Those planes fit in a four-space clique but in no point clique.

## 4. Point preservation implies semilinearity

Suppose an automorphism preserves the point family. We have an induced point permutation preserving perpendicularity by point-plane incidence. We detail the coordinate reconstruction to cover the smallest fields and all Witt indices at once.

For a point $[e]$ the group $R_e$ is generated by the groups $U_P$ for planes $P$ through it. This follows from the additive law (2) and the spanning of $e^\perp/ke$ by singular directions. After an isometry let the permutation fix $[e],[f]$ with $B(e,f)=1$, and write $H=\langle e,f\rangle^\perp$. The chart
$$
          p(v)=[f+v-Q(v)e]\qquad (v\in H)
$$
has translations by $R_e$. Since the permutation fixes the origin $[f]$ and preserves this group, it acts in the chart by an additive bijection $T:H\to H$. It preserves $Q(v)=0$ in both directions by perpendicularity to $[f]$.

We show that $T$ preserves the individual $k$-lines of singular directions as a family. On singular vectors, perpendicularity is detected by singularity of the sum. For a nonzero singular $v$ in $H$, the singular vectors perpendicular to it span $v^\perp$ because the residual index in $H$ at $[v]$ is at least one. Consequently among nonzero singular vectors the set of singular perpendiculars determines the line uniquely by nondegeneracy. Thus $T(av)=\rho_v(a)T(v)$ on such a line with $\rho_v$ additive, bijective, and fixing one. For independent perpendicular singular $v,w$ compare the formulas on $v,w,v+w$. This gives $\rho_v=\rho_w=\rho_{v+w}$. The graph of singular vectors with edges for independent perpendicularity is connected. Proportional vectors have a common independent singular perpendicular and a nonperpendicular pair has one in its perpendicular complement, since $H$ has rank at least two. We get a single $\rho$, multiplicative by applying the formula successively to $b v$ and $a(b v)$. Since the singular vectors span $H$, $T$ is $\rho$-semilinear.

Take a hyperbolic pair $u,w$ of $H$ with $B(u,w)=1$. Then $c=B(Tu,Tw)\ne0$. The perpendicular complement of their span is generated by its singular vectors, so $T$ sends it to the perpendicular complement of their images. For $z$ in that complement, singularity of $u+z-Q(z)w$ now gives $Q(Tz)=c\,\rho(Q(z))$. Expanding on the whole orthogonal sum gives this same formula throughout $H$. The semilinear similitude sending $f\mapsto f$, $e\mapsto c e$ and acting by $T$ on $H$ induces the required chart permutation. Any point other than $[e]$ outside the chart is $[z+a e]$ for a nonzero singular $z\in H$. Its perpendiculars in the chart are precisely the affine hyperplane $B(z,v)=-a$, determining this point uniquely. Thus we recover the whole point action.

Conversely each projective semilinear similitude normalizes $E$ by its definition as the derived group of the isometries, and permutes the point cliques in the indicated manner. The action of $S$ on points is faithful by the scalar test of §1. Equivariance of conjugation therefore gives the original automorphism. Semilinear actions are faithful modulo scalars, since fixing a projective line pointwise on a singular plane kills the field action by testing $[e_1+t e_2]$ for all $t$. The field projection is then well-defined and cyclic. This completes the geometry theorem.

## 5. Bounds and input versions

The supplied models are those of [the v2 exterior-coordinate calculation](../../B5/Orthogonal.md#2-the-reduction-from-the-precise-indexed-tables). The proof uses the Sylow and table facts of [Part I, Chapters 1](../../OddOrder/01-arithmetic.tex) and [2](../../OddOrder/02-solvable.tex) and the finite field facts of [Chapter 3](../../OddOrder/03-characters.tex) at revision d569d99db39c943f120813d6bd173989c65785e9. All spaces, flags, products and transformations are lists of bounded field tuples or of given group elements. In particular $q^{n-2}\le |S|$ from the point radical, the planes are a sublist of spans of ordered pairs of vectors, and clique choices are masks on this list. Connectivity needs only paths of length bounded by the number of vertices, or the explicit paths given above. The recovery argument does not quantify over unspecified geometries or rely on an infinite form of the fundamental theorem of polar spaces.
