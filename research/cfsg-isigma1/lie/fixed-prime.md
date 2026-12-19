# Removing the descending-chain argument for a rational element of order p

Working proof, 18 December 2026 UTC. The [source map](README.md) gives the exact Lean occurrences. This replaces the geometric step in `E7RationalFourFixedPrime.lean` which goes through a Sylow union and Zariski closure in `FrobeniusFixedPrimeOrder.lean`. It uses [L1–L4](bounded-words.md) and [C1–C4](components.md). All groups below are groups of points over $k=\overline{\mathbf F}_p$.

**Finite-input claim.** Write $F(g)=g^{[q]}$ with $q=p^e>1$. Let $Z\le {\rm GL}_n(k)$ be a constructible subgroup given by a finite formula and preserved by $F$. Suppose $Z$ contains the image of a nonconstant polynomial homomorphism $c\colon (k,+)\to Z$. Then $Z^\circ$ contains a matrix of order $p$ with entries in $\mathbf F_q$. There is a primitive recursive procedure giving that matrix from the data.

By C4, $H=Z^\circ$ is closed, irreducible and explicitly available. The image of $c$ lies in $H$ by irreducibility and $c(0)=1$. For $F$-stable sets of matrices over $k$, forward invariance implies equality since each point lies on a finite orbit. Frobenius takes closed sets to closed sets by raising the coefficients of their equations to the $q$-th power. In particular $F(H)=H$.

## P1. Choose a maximal dimension

For a full flag $B$ in $k^n$ let $N_B$ be the upper unitriangular group relative to a basis of the flag. Its conditions are affine linear in the matrix,
$$
(g-I)B_i\subseteq B_{i-1}\qquad(1\le i\le n).
$$
Set $K_B=H\cap N_B$ and $U_B=K_B^\circ$. The dimensions of $K_B$ and $U_B$ agree by C3 and C4. Indeed a finite union of translates of $U_B$ cannot have a larger independent coordinate subset, since a product of nonzero equations on the respective projections is again a nonzero equation.

Choose $B$ maximizing $d(K_B)$. Existence and bounded selection use L1 with the flag represented by an invertible matrix. For each subset of coordinates, project the relation defining $K_B$ with the flag variables retained. For a given flag, independence means that in one disjunct all equations are identically zero in the projected variables and the product of inequations is a nonzero polynomial in them. Testing these coefficients gives a Boolean formula in the flag variables, by L2. Thus one can use L1 on each of the finitely many candidate sizes.

The maximum is positive. Choose a finite list of points $c(t)$ whose differences $c(t)-I$ span all these differences by repeated projection outside the current span, at most $n^2$ times. The chosen points generate a finite elementary abelian $p$-group over a common finite field, by additivity. A finite $p$-group in characteristic $p$ fixes a complete flag pointwise on each successive quotient. Indeed in a nonzero finite vector space over the common field the number of fixed vectors is divisible by $p$ by the orbit count and includes zero. Take a nonzero fixed vector and repeat in the quotient. The linear flag conditions then hold on all $c(t)$. A nonconstant polynomial in one variable satisfies no nonzero univariate equation as a function on $k$, by the grid. Hence $d(K_B)\ge1$ for a maximizing flag.

## P2. Conjugate and descend

Set $U=U_B$ for the chosen flag. Frobenius preserves the independent-coordinate test, so $F(U)=U_{F(B)}$ has the same maximal dimension. Select at most $n^2$ elements from each of $U,F(U)$ whose differences from the identity span the corresponding spaces, as in P1. Put all chosen matrices, flag bases and defining coefficients in a common finite field $L$. Each chosen family generates a finite $p$-group, since each is contained in a unitriangular group over $L$ in its indicated basis.

In the finite group $H\cap {\rm GL}_n(L)$ take a Sylow $p$-subgroup containing the family from $F(U)$. By finite Sylow conjugacy, there is $x\in H\cap {\rm GL}_n(L)$ taking the family from $U$ into that same Sylow subgroup by conjugation. Triangularize the Sylow subgroup as above, obtaining a flag $D$. The linear equations defining $N_D$ extend from the selected families to all of $xUx^{-1}$ and $F(U)$. Both lie in $K_D$, hence in $U_D$ by irreducibility and containing $1$.

The three groups have equal dimension by maximality and C3. A closed irreducible subset of an irreducible set with the same dimension is the entire set by the identity transfer in L2 and C3. Thus
$$
F(U)=U_D=xUx^{-1}.
$$
Apply LL on $H$ using C3 and C5 to obtain $g\in H$ with $g^{-1}F(g)=x^{-1}$. The group $W=gUg^{-1}$ now satisfies $F(W)=W$, is positive-dimensional and irreducible, and lies in the unitriangular group of a flag over $k$. No descent of the individual flag $B$ has been assumed.

## P3. Find a rational element

There is a basis over $\mathbf F_q$ making $W$ unitriangular. The common fixed subspace is nonzero and is cut out by a finite basis of the equations $(w-I)v=0$, obtained by the span procedure in P1. It is $F$-stable, so its reduced row echelon description is fixed by $F$ by uniqueness. This gives a nonzero fixed vector over $\mathbf F_q$. In the quotient by its line, the images of a triangularizing flag still give a filtration with trivial successive actions. Deleting repeated spaces gives a full flag. Repeat in this quotient and lift its rational basis.

Choose a matrix entry above the diagonal with least gap $j-i$ that is nonzero somewhere on $W$. The function $f(w)=w_{ij}$ is an additive homomorphism by matrix multiplication and the vanishing of all smaller gaps. It commutes with $F$. Its image is irreducible, constructible and has more than one point, hence is cofinite in $k$. Indeed a univariate constructible subset is finite or cofinite by its equations, and a finite set of more than one point is reducible. A cofinite additive subgroup is all of $k$ since two cofinite translates intersect. Each assertion can be checked using L1 and one-variable polynomial root bounds.

The kernel $K$ is a proper closed $F$-stable subgroup of $W$. If $K^\circ$ has positive dimension, replace $W$ by $K^\circ$ and repeat. Its dimension is smaller by L2 and C3. There can be at most $n^2$ such descents. Otherwise $K$ is finite by C4 and the zero-dimensional projection bound in C2. Enumerate it by repeated L1 applications up to that bound.

If a nonidentity element of $K$ is fixed by $F$, keep it. Otherwise the map $a\mapsto aF(a)^{-1}$ is a bijection on $K$, since equality of two values forces their quotient in the order $b^{-1}a$ to be fixed. Choose $w$ with $f(w)=1$. Then $w^{-1}F(w)\in K$. Take $a\in K$ satisfying $aF(a)^{-1}=w^{-1}F(w)$. The element $wa$ is fixed, and $f(wa)=1$. In either case we have a nontrivial fixed unitriangular matrix. Take its last nonidentity successive $p$-power to get order $p$. For $p^s\ge n$ the $p^s$-power is already the identity.

## P4. Generality of the replacement

The polynomial curve hypothesis matches the $E_7$ caller. For the more general infinite $p$-subgroup premise in the intermediate Lean statement, only a large finite supply of matrices is needed. The L1 projection formulas in P1 yield a uniform degree bound $D\ge1$ for a nonzero equation on any dependent one-coordinate projection, valid for every flag. If all $K_B$ have dimension zero, each has at most $D^{n^2}$ points. More than this many distinct elements from a $p$-subgroup of $H$ generate a finite group over a common finite field. It is a $p$-group by Cauchy's theorem, so it triangularizes and contradicts that bound. This gives a numerical sufficient hypothesis for the same conclusion. No algorithm for sampling from an arbitrarily presented infinite subgroup is asserted.

