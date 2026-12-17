# Reconstructing the formal arc group in characteristic zero

Working note dated 17 December 2026 UTC.

## CLN26. Countable reconstruction and bounded-below realizations

Use the couniversal coalgebra of the exact faithful finite-dimensional fiber $\omega$. The pair $(X,v)$ with $v\in\omega X$ ranges over a cofiltered category because direct sums and equalizers exist and $\omega$ is exact. Its opposite colimit of $\omega X^*$ equals the matrix coefficient coend, by codiagonal and scalar maps. Thus $[\lambda,v]=0$ iff $\lambda$ vanishes on the smallest subobject containing $v$. It follows that all fiber subcomodules come from subobjects. The graph of any comodule arrow then gives fullness. Every finite comodule embeds by its coaction in finitely many copies of the coalgebra, inside a finite sum of coefficient images of objects. Hence all finite comodules occur. Products are given by tensoring entries, with no assumption of commutativity for the radial category. 

For a split reductive group with normal positive kernel use the dg category $A$ of normalized rational cochains on finite simples, relative to the reductive factor. Its degree-zero arrows are the scalar identities. For the flag group take the diagonal torus for the reductive factor. The homogeneous normalized resolution $I(S)$ by regular functions on products of the kernel is cofree and has cup action $A(S,T)\otimes I(S)\to I(T)$. The realization of a bounded-below semi-free right $A$-module $M$ is $\Phi M=M\otimes_A I$. It is termwise injective and $\operatorname{Hom}(S,\Phi M)=M(S)$ exactly. All bounded-below modules admit such models by contracting the normalized free bar layers over the field before descending in bar length. Mapping between the resulting bounded-below injectives is fully faithful by lifting on generators, using $\operatorname{Hom}(I(S),\Phi N)\to\operatorname{Hom}(S,\Phi N)$ with cup section and acyclic kernel. Arbitrary bounded-below complexes $X$ are treated via the right module $\operatorname{Hom}(S,I(X))$ with right cup action. Evaluation gives $\Phi M\to I(X)$ detected by the ordinary finite simple tests. This supplies a presentation for all bounded-below coefficients and truncation comparisons without presupposing an Ind-category theorem or a table of cohomologies of all transformations.

## CLN27. Bypassing the first-jet calculation and projective duality

For the group $\Pi=\mathrm{GL}_2\ltimes U$ reconstructed from the annular heart, the only input required from the first jet in the flag calculation of X-flag is $H^2(\Pi,\operatorname{Ad})_{q=2}=0$. This is immediate since normalized $U$ cochains have weight at least twice their length and the constants are reductive. Surjectivity of the wire on first jets follows independently from the two flag placements and the switch, which conjugate a constant root into the first opposite root.

Let $I=B\ltimes U$ and $L$ be the quotient line of $V$ at the upper triangular Borel. Denote restriction by $p^*$ and its module right adjoint by $p_*$. For $j=0,1,2$ one has $p_* (L^j\otimes p^*W)=\operatorname{Sym}^j V\otimes W$ and this vanishes for $j=-1$. Resolve $W$ first on $U$, so the test on the terms is an ordinary Borel test on a union of $\mathrm{GL}_2$ modules. For its upper root $\mathbb G_a$ the derivative of polynomials gives the length-one injective resolution, and $S^n V\det^r$ has a simple explicit derivative matrix. After twisting by $L^j$, degree one would require $-n-j-2=0$, impossible for $j\ge-1$.

Use the flag comparison cone $C$ of X-flag. Geometry gives $p_* C=D\langle2,2\rangle$ in $(\delta,q)$ notation, $p_*(L C)=0$. Multiplying $0\to \det\cdot L^{-1}\to V\to L\to0$ by $L C$ gives
$$
 p_*(L^2 C)= \det\otimes p_* C[1].
$$
The counit $p^*p_*(L^2 C)\to L^2 C$ is an equivalence since it is one after applying $p_*$ both without twist and with $L^{-1}$. The two tests detect all equivalences by the same exact sequence and the fact that all simple $I$-representations are characters. This replaces relative projective duality. Nonvanishing of the boundary of the leading line is checked on the dot as in X-flag.

## CLN28. A direct Laplacian

Let $G=\mathrm{PGL}_2$, $U_1$ the positive jets in $G[[u]]$. Finite positive jets have polynomial coordinates by determinant-one normalization. The polynomial differential forms are an injective resolution of the unit for $U_1$, contracted by the Euler vector field in positive ordinary polynomial degree. Left-invariant forms identify the invariant complex with the dual of the exterior Lie boundary of $\mathfrak n=u\mathfrak{sl}_2[u]$, in fixed rotation weight. The constants are reductive by the direct matrix coalgebra calculation.

Choose $e_1,e_2,e_3$ with bracket $\epsilon_{ijk}e_k$, orthonormal for the invariant form, and use orthonormal modes $x_p=xu^p$. The Lie boundary $b$ sends $x_p\wedge y_q$ to $[x,y]_{p+q}$ and its transpose $d$ is the derivation given by
$$
 d x_p=\tfrac12\sum_{i=1}^3\sum_{r=1}^{p-1}(e_i)_r\wedge[x,e_i]_{p-r}.
$$
Then
$$
 bd+db=N+\tfrac12\sum_i(\operatorname{ad} e_i)^2,
$$
where $N$ sums the mode numbers. On singles the result is $(p-1)x_p$. The cross term on a pair is $d[x_p,y_q]-\operatorname{ad}x_p\,dy_q+\operatorname{ad}y_q\,dx_p$. After skew-adjointness transfers the adjoint from the first factor to the second, the coefficient of $[x,[y,e_i]]$ at the second factor is $1-[r<q]-[r>q]=[r=q]$ inside the half sum. The coefficient of $[y,[x,e_i]]$ is $-[r=p]$. Skew-adjointness again gives the sum of $[e_i,x]_p\wedge[e_i,y]_q$. These single and pair calculations exhaust the identity by the distinct-factor cancellations. On invariants it gives $N$ times the identity. Thus every positive weight has a contraction in characteristic zero. This avoids ind-projective schemes, formal functions and normality arguments of the mixed-characteristic route.

## CLN29. No use of a quotient-flatness theorem

The switch gives an exact Laurent identity on flag matrices, so constant root subgroups and their iterated opposite conjugations map onto all elementary jet matrices. Thus $\mathcal O(U_1)$ injects in $\mathcal O(U)$ by testing ordinary jets on rational points. Consider a least positive weight $n$ where the inclusion is not onto. Every product of lower positive weights belongs to the image, so functionals on the cokernel give tangent derivations on $U$ annihilating the whole image. Extend to the flag group by killing constant directions. This tangent kernel is stable under the flag automorphism and Weyl conjugation. Their composites shift a weight by every integral multiple of its diagonal weight, forcing diagonal weight zero by nonnegativity. This holds also for countable coefficient spaces by an individual linear functional test. The cokernel is consequently a trivial constant representation. Lift a nonzero class to a constant-invariant function using semisimplicity. Its reduced coproduct is an invariant normalized two-cocycle in $\mathcal O(U_1)$ by the minimality of $n$. CLN28 supplies an invariant primitive for this cocycle, leaving a nonzero invariant additive character on $U$. The unit endomorphism calculation in the annulus excludes this. This argument uses only number induction on $n$ and explicit finite coaction expressions.

