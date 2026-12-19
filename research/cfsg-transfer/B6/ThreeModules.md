# Binary modules for the linear and unitary groups in dimension three

Let $q=2^n$, $n\ge2$. We give an elementary calculation for
$$
           H=\mathrm{SL}_3(q)\quad\text{or}\quad
           H=\mathrm{SU}_3(q).
$$
For the unitary group use the anti-diagonal Hermitian form over $k=\mathbb F_{q^2}$, with $\bar x=x^q$. All modules below may be extended to a larger finite field of characteristic two. The calculation will be used in [EvenThree.md](EvenThree.md).

**Lemma.** Suppose $X$ is a binary module on which $H$ acts nontrivially. In the linear case suppose also that the multiset of simple constituents after scalar extension is invariant under inverse transpose. Then for any nonidentity transvection $t$ the displacement $t-1$ on $X$ has rank at least $2n$.

The argument constructs the simple modules directly from functions on a finite 2-group. The two source results being compared are [linear self-dual sections](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/Constrained/Setup/X7SecTop.lean) and [unitary exclusion](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/Constrained/Setup/X5Final.lean).

## 1. A finite counting principle for simple modules

We record the details to avoid invoking a classification of modular representations. For a finite group $H$ over a finite field $K$ of characteristic two, a collection of pairwise nonisomorphic simple $K H$-modules with endomorphism ring $K$ has size at most the number of conjugacy classes of odd-order elements.

Indeed the linear span of the simultaneous action matrices is the full product of the matrix algebras. For each simple module $V_i$ take $\dim V_i$ copies and place a basis in the corresponding coordinates of a single tuple. The span of its orbit is the entire direct sum. Otherwise a maximal proper submodule over that span would give a nonzero map onto a simple quotient annihilating the tuple. The quotient is isomorphic to one of the $V_i$, by restricting the map to individual summands. By simplicity and the endomorphism assertion such a map would give a nonzero scalar relation among the chosen basis vectors of that $V_i$. This proves the matrix span statement. Therefore the traces of the simple modules are linearly independent functions on $H$, by testing the single diagonal matrix units. Each trace depends only on the conjugacy class of the odd part. In fact the commuting 2-part is unipotent and on each eigenspace of the odd part has trace equal to the dimension, after splitting the eigenvalues. This proves the count.

For any particular $X$ one can arrange that the endomorphism condition holds on its simple constituents after finite scalar extension. For a simple factor having a nonscalar commuting endomorphism, adjoin an eigenvalue of that endomorphism. Its eigenspace is proper nonzero and invariant, so the composition length increases. A simple factor already having the scalar endomorphism condition remains simple by the matrix span result. Thus a finite iteration suffices, with at most $\dim X$ extensions of degrees at most $\dim X$. Composition multisets are independent of the series by the elementary refinement argument. For two distinct maximal submodules, pass to their intersection and use the two quotient isomorphisms before inducting in smaller dimension.

## 2. The odd classes

In either group there are at most $q^2$ conjugacy classes of odd-order elements. In the linear case such elements are semisimple, and the two free coefficients of the characteristic polynomial determine the general linear conjugacy class, by decomposing into irreducible polynomial spaces. The centralizer has all determinants, by multiplication on one irreducible summand and surjectivity of the finite-field norm. Thus this is a single special linear class.

In the unitary case the eigenvalues are stable under $\lambda\mapsto\lambda^{-q}$, and the determinant is one. Hence the characteristic polynomial is
$$
                          T^3+aT^2+\bar a T+1 .
$$
If the eigenvalues lie in $k$, the norm-one eigenspaces are mutually orthogonal nondegenerate spaces. Each non-norm-one eigenvalue pairs only with its distinct inverse conjugate, giving a hyperbolic plane. This determines the unitary class since nondegenerate Hermitian spaces of a given dimension over $k$ are isometric. For the latter fact, a vector of nonzero norm exists by varying the scalar in the sum of two vectors with nonzero pairing, then scale by norm surjectivity and induct on the perpendicular space. A norm-one line is available in the eigenspace decomposition in dimension three, so the centralizer supplies every norm-one determinant.

The remaining polynomial is irreducible of degree three. Indeed a degree-two orbit together with one rational eigenvalue would make the $q^2$-power permutation a transposition, impossible for the square of $\lambda\mapsto\lambda^{-q}$ on at most three eigenvalues. In the irreducible case identify the plane of dimension three over $k$ with $K_3=\mathbb F_{q^6}$ and the operator with multiplication by $\lambda$. Then $\lambda^{q^3+1}=1$ since the inverse-conjugate permutation has order three. The Hermitian adjoint on the scalar algebra is $x\mapsto x^{q^3}$, as follows on the generator and on $k$. Consequently the invariant forms, taken linear in the first argument, are
$$
        (x,y)\longmapsto \operatorname{Tr}_{K_3/k}(c x y^{q^3}),
                      \qquad c\in\mathbb F_{q^3}^{\times}.
$$
Indeed write the functional at $y=1$ using the nondegenerate trace pairing, move scalars by the adjoint and use Hermitian symmetry. These forms are equivalent by multiplicative norm surjectivity. The centralizer contains the cyclic group of order $q^3+1$ of multiplications preserving the form. Its determinants are all $q+1$ norm-one scalars since
$$
            \gcd(q^3+1,q^4+q^2+1)=q^2-q+1 .
$$
Thus again the unitary class does not split on restricting to determinant one. This proves the bound.

## 3. Explicit simple modules

Use the natural three-space $V$, its dual $V^*$, the trace-zero endomorphisms $A$ with conjugation action, and the trivial line. For each digit $i=0,\ldots,n-1$ choose one of these four and twist by the $2^i$-power on matrix coefficients. Take their tensor product. We claim these $4^n=q^2$ modules are absolutely simple and pairwise nonisomorphic.

Take the distinguished vectors $e_1$, $e_3^*$, $e_1 e_3^*$ and $1$ respectively, and their tensor $w$. The upper unitriangular group fixes $w$. We show that the orbit under the **lower** unitriangular subgroup $U$ spans the tensor product. Write
$$
             u(x,y,z)=
         \begin{pmatrix}
             1&0&0\\ x&1&0\\ z&y&1
         \end{pmatrix}.
$$
For the linear group all three parameters lie in $\mathbb F_q$. For the unitary group $x,z\in k$, $y=\bar x$ and $z+\bar z=x\bar x$. In either case $|U|=q^3$. The orbit vectors for $V,V^*$ have coordinates
$$
                   (1,x,z),\qquad (xy+z,y,1),
$$
and those for $A$ are their outer products.

First choose $A$ in **every** digit. The resulting dimension is $8^n=q^3$. The sum of the orbit vectors over $U$ is nonzero. Look at the tensor coordinate where every factor contributes the entry in row 3, column 1. The sum of this coordinate is
$$
                         \sum_U \big(z(xy+z)\big)^{q-1}=1.
$$
In the linear case, summing first over $x$ leaves just the highest power $x^{q-1}$, giving sums of $y^{q-1},z^{q-1}$, each one. In the unitary case $xy+z=\bar z$ and the summand is one exactly when $z\ne0$. Among the $q^3$ group elements only the identity has $z=0$. The orbit map from the regular module of $U$ is therefore injective. Otherwise its kernel, a nonzero $U$-invariant space, would contain a nonzero fixed vector by the fixed-point count, hence the sum of the standard basis. By dimension it is an isomorphism.

It follows that the coefficient functions of $A$ on $U$, multiplied with all successive Frobenius twists, give an injective evaluation map from the tensor of the dual spaces. For each digit the functions for $V,V^*$ and the trivial line lie in the coefficient space for $A$, by the constant entries 1 in the two displayed triples. Each triple is linearly independent as functions. This is immediate in the linear case, and in the unitary case varying $z$ for fixed $x$ gives independence of its coefficient, then varying $x$ gives independence of the other two. Therefore the evaluation remains injective on the tensor of the chosen subspaces. Equivalently the orbit of $w$ spans for **every** choice of digits.

The trace pairing on $A$ is nondegenerate, since the scalar matrices split off in dimension three in characteristic two. Thus the dual products are again among the displayed products. The dual is cyclic under the upper unitriangular group, by transporting the lower orbit calculation through the reversing permutation matrix. Hence the upper group has at most a one-dimensional fixed space on the original module, by duality with the cyclic module's coinvariants. The space is exactly the line of $w$. Every nonzero invariant subspace contains a fixed vector for this 2-group, and thus contains $w$ and its orbit. This proves simplicity over every finite extension and the scalar endomorphism assertion as well.

To distinguish the products, record the digits of two integers $a,b$ between 0 and $q-1$. The digit pairs for the trivial, natural, dual and adjoint choice are respectively $(0,0),(1,0),(0,1),(1,1)$. In the linear group the diagonal torus acts on the fixed line by $t_1^a t_3^{-b}$, where $t_1,t_3$ are independent. This determines $a,b$ modulo $q-1$. A zero digit string and the all-ones string are distinguished by whether the corresponding lower simple root subgroup fixes the line, since the $21$-root acts on $e_1$ and the $32$-root on $e_3^*$. A changed pure tensor line cannot agree with the original unless each factor line agrees. In the unitary group the diagonal matrix
$$
                      h_c=\operatorname{diag}(c,\bar c/c,\bar c^{-1})
$$
acts by $c^{a+qb}$. This determines the integer from 0 to $q^2-1$ except for the two ends, which are distinguished by dimension. The claim follows. By §§1–2 these products exhaust the absolute simple constituents needed for $X$.

## 4. The displacement estimate

A transvection of $H$ has displacement ranks 1 on $V,V^*$ and 4 on $A$. Indeed the commuting space of a transvection on all three-by-three matrices has dimension five, as seen by commuting with the matrix unit $e_1 e_3^*$. Restricting to trace zero drops its dimension to four by the identity matrix. For an involution acting on a tensor product the quantity
$$
                 \dim V-2\operatorname{rank}(t-1)
$$
is multiplicative, using the two possible unipotent Jordan blocks. The tensor of a two-dimensional regular block with any module is free for the involution, by transporting a basis to the interchanged copy. Thus a product with $k_0$ nontrivial digits has displacement rank at least $(3^{k_0}-1)/2$, and a single adjoint digit gives rank four.

The binary constituent multiset is invariant under Frobenius. Frobenius rotates the slots, and in the unitary case passing the last slot interchanges natural and dual since the $q$-power action is the contragredient up to the reversing matrix. If the orbit length is $e$, the support is invariant by shifting $e$ positions modulo $n$. Thus $e k_0\ge n$. For $k_0\ge2$ the rank bound is at least $2k_0$, giving at least $2n$ on the orbit. A single adjoint digit likewise suffices. A single natural or dual digit has orbit length $2n$ in the unitary case, and in the linear case its length-$n$ orbit and the distinct dual orbit both occur by the hypothesis. Thus these also contribute at least $2n$.

Some nontrivial constituent occurs since $H$ is perfect, as shown in EvenThree.md, and an action trivial on all layers would be unitriangular. Displacement rank on the whole space is at least the sum on the layers, by the kernel bound on a short exact sequence. This proves the lemma.

The tensor dimensions are at most $q^3$. The class count, orbit maps and refinements of finite-dimensional subspaces are finite table computations. The field extensions in §1 have a primitive recursive bound from the indicated dimension descent, so all scalar extension arguments can use finite fields with the bounded-induction convention of B6.md.
