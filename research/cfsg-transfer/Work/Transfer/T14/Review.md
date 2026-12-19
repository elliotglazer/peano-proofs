# Second reading of the standard-type transfer

The references and revision are those of [T28](../T28.md). Write S for CFSG/LocalAnalysis/StandardType and P for CFSG/LieType/Steinberg. The only extra transfer step I found necessary concerns maps defined on the entire special linear group over the closure. Section 2 gives an explicit argument at the two uses. It also supplies the field descent required there.

## 1. The product bound

The proof in [Fixed F1](../T28/Fixed.md) works uniformly in the matrix size. One can use the stronger bound $\langle X\rangle=X^{2n^2}$ suggested by the lead. Indeed set $d=n^2$ and include $X^0=\{I\}$ as a constant rational image. If $X^{2i+1}\ne X^{2i}$, the F1 separator at $m=i$ gives a polynomial $P$ zero on $X^i$ and nonzero somewhere on $X^{5i+2}$. This works also for $i=0$. By [Geometry §2](../../../Transfer/Geometry.md) find a shortest product $x_1\cdots x_k$ where $P$ is nonzero, using the bounded list $i+1\le k\le5i+2$. Put
$$
              Q_i(A)=P(Ax_{i+2}\cdots x_k).
$$
The suffix may be empty. Evaluation on $X^i$ now uses words of length $k-1$, so is identically zero. The length $i+1$ prefix witnesses nonvanishing on $X^{i+1}$. Right multiplication by the constant suffix is linear on matrix entries and does not increase the degree.

If all $i=0,\ldots,d$ give strict differences, take one finite coefficient field containing the $d+1$ lists, including suffix entries. The monomial count of F1 gives a nonzero formal relation among the $Q_i$. At step $j$ pull it back to the rational parameters of $X^{j+1}$. After clearing denominators cancel the common last-variable power using nonvanishing of that pullback of $Q_j$. Restrict to $X^j$, setting the last variable to zero. A nonzero formal relation remains because the formal common power had been removed. At $j=0$ this makes a nonzero constant vanish at $I$. The resulting equality at some $2i\le2d$ persists under right multiplication by $X$. All zero tests, shortest choices, degree comparisons and cancellations use bounded polynomial lists. There is no induction on sets of polynomials.

## 2. The closure-valued frame at the fixed-group calculation

S/GGLangRatFixedChassis 227–257,473–489 really needs only perfect subgroups of the finite fixed table at **positive** stride. However, at S/GGLangRatBCoreA 161–193,233–244,257–272 one must first supply a frame map $\psi$ out of $\mathrm{SL}_\nu(k)$ for $k=\overline{\mathbb F}_2$. S/GGLangRatBFrame 148–175 uses HardMathSupport/Timmesfeld/CrossChar/TwCompSUFrame 24–46 and TwCompChain 462–489, which invoke a completion with infinite source and target. The finite-target argument of [Root R3–R5](../T28/Root.md) applies after the following specialization.

### The graph

Keep the same chain of length $\nu-1\ge2$ from the root test in S/GGLangRatBFrame 109–147. Its Gram matrix is that of $A_{\nu-1}$ in $E_7$ or $E_8$, so $\nu\le9$. Label the roots by $\alpha_{ij}$ corresponding to $e_i-e_j$, including the Weyl transport. Consecutive sums give the roots for $i<j$ and negatives give the other orientation. Indeed each successive addition along the chain is reflection across the next simple root. Independent simple vectors make these $\nu(\nu-1)$ roots distinct, and the supplied root count and chain span identify the component. Use the pairs
$$
        \big(I+tE_{ij},\,x_{\alpha_{ij}}(t)\big),\qquad i\ne j,\quad t\in k,
$$
where $x$ is the pinned root parametrization. The case of characteristic two is essential to using these unsigned pairs.

For a finite list of parameters work first over one finite extension containing all of them. On this field the first projection of the generated graph is injective. Indeed the second coordinates satisfy additivity and the same nonopposite commutator formulas as the first. Distinct nonopposite roots on the chain have a sum root precisely for a concatenation in one order or the other, by the Gram calculation and the common squared length two. In this case the only term is at the sum, with coefficient $\pm1$ by the simply laced formula used at TwCompChain 491–509. The signs coincide in the field, and all other nonopposite commutators are trivial. Apply R4 to P/Classical/SpecialLinear 176–196,206–235,853–871. The hypothesis there is $\nu-1\ge2$ even for the finite field of two elements, and the whole target matrix group over this extension is finite.

Consequently two words with the same first coordinate give the same second coordinate, by taking a common finite field for both. The first projection is onto by elementary elimination, and the second projection has precisely the root span as image. This is the frame in TwCompSL 27–33 with transvection units one. Every kernel element is central in $\mathrm{SL}_\nu(k)$ since its finite-field restriction has proper kernel, central by quasisimplicity of $\mathrm{SL}_\nu$ for $\nu\ge3$, and each such restriction is nontrivial on the transvections. Use a common field containing the kernel element and each test matrix. To interpret the graph by a single bounded field test, place the pairs in two diagonal blocks, take one symmetric pass through the finitely many parameter curves as in F1 and apply §1 to that block size. This construction selects no arbitrary function on the closure.

### The twist and descent

Let $\sigma$ be the step of Fixed F2, let $s>0$ be the orbit length of this component and put $Q=q^s$. Iteration on the root groups gives $\sigma^s\psi=\psi\Phi'$ where
$$
   \Phi'(X)=M F_0(X)M^{-1},\qquad
   F_0(X)=X^{[Q]}\quad\text{or}\quad (X^{[Q]})^{-T}.
$$
Here $X^{[Q]}$ is entrywise powering. The two alternatives are the permutation of indices or the permutation with arrows reversed at S/GGLangRatBCoreA 226–233,245–257. The source choices of $M$ are the $B^{-1}$ of GGLangRatBAutSplit 242–278 and GGLangRatBAutUnitary 168–211. Explicitly, the nonzero coefficients $\beta_{ij}$ on the transvections satisfy $\beta_{ij}\beta_{jk}=\beta_{ik}$ on distinct triples by taking commutators. Reversed arrows give the same rule in characteristic two. Taking a third index also gives $\beta_{ij}\beta_{ji}=1$. Thus the coefficients are ratios of a list of units, giving a diagonal and permutation conjugator, with inverse ratios for reversed arrows. Scale it to determinant one by extracting a $\nu$th root. The equality of the maps follows on the transvection pairs and hence on every word.

Apply [T03/Lang §2](../T03/Lang.md) to $\mathrm{SL}_\nu(k)$ with $F_0$. The group has the required product test by the symmetric pass through the elementary curves and §1, $F_0$ is polynomial there by the determinant-one adjugate, and its square is entrywise $Q^2$ powering. There are only the dimensions three through nine. Choose $h$ with $h^{-1}F_0(h)=M$. Conjugation by $h$ carries $\Phi'$ to $F_0$. The fixed group $U$ is therefore isomorphic to $\mathrm{SL}_\nu(Q)$ or $\mathrm{SU}_\nu(Q)$, using the $Q^2$ field and its $Q$th-power involution in the second case. This gives a concrete finite table and its embedding. Perfectness is available except for the unitary parameter $(3,2)$, which is excluded below.

### Which rational component is obtained

Write $H$ for the root span of this orbit before taking fixed points. The map
$$
  \pi:\mathrm{SL}_\nu(k)^s\longrightarrow H,\qquad
  (u_j)_{j<s}\longmapsto\prod_{j<s}\sigma^j\psi(u_j)
$$
is an epimorphism. Different kernel components have orthogonal roots, hence commuting root groups, and the factors exhaust the orbit. The kernel is central. For a tuple in the kernel the image of each factor commutes with its whole image group since it equals the inverse product of the other factors. Its commutators upstairs therefore lie in the central kernel of that factor. The resulting commutator map into the center is a homomorphism and vanishes by perfectness. This last property follows also by expressing any elementary matrix as a commutator using a third index. Thus each coordinate is central.

The step lifts to $(u_0,\ldots,u_{s-1})\mapsto(\Phi'(u_{s-1}),u_0,\ldots,u_{s-2})$. Its fixed tuples are the diagonal copy of $U$. Let $V$ be its image, $D$ the fixed model, $\Gamma=D'$ and $R=H\cap\Gamma$ as in HardMathSupport/Timmesfeld/LangTorus/Defs 44–49,97–110. For any two elements of $R$ choose lifts under $\pi$. Each lift differs from its transform by a central kernel element. Their commutator is fixed upstairs, hence $R'\le V$. In the unitary $(3,2)$ case, $U$ has order $216$ and is soluble, contradicting the assumed quasisimplicity of $R'$. This is the exclusion needed before S/GGLangRatBFixedPerfect 64–89. Otherwise $V$ is perfect and $V\le D$, so $V\le\Gamma$ and $V\le R$. It follows that $V\le R'$ as well. Thus $R'$ is a **central quotient** of the indicated finite $U$, with the parameter $Q$ of S/GGLangRatFieldTypeA 115–142,164–212. The rank-one branch at 69–86 has its own hypothesis and is unchanged.

For the separate join at S/GGLangRatFixedChassis 473–489 use $\psi(U)$ in the *single* component. It is perfect and is fixed by $\sigma^s$ by intertwining. This is the subgroup required for the orbit diagonal at S/GGLangRatBCoreA 236–244,264–272. The two uses distinguish the single return from the cyclic permutation of the full orbit. Neither assumes surjectivity on fixed points of a central quotient.

## 3. Verdict

With §2 the variable-size calculation and the fixed-table and field steps reviewed in [Fixed F1–F4](../T28/Fixed.md) pass at their stated consumers. The other descent in [Seitz S5](../T28/Seitz.md) keeps the rational diagonal factor until the Cartan determinant power can be removed. In the odd $D_4$ graph calculation the conjugator need only be inner-diagonal, whereas its order-dividing-three output lands in the root-generated group using the determinant four. This matches LieType/SeitzGeneration/ExcWideThree/Parrott/D4Graph/ClassOdd/Shintani 200–228.

[T15 §5.1](../T15.md) and [T25 Scalars §2](../T25/Scalars.md) agree at LieType/Chevalley/RootWeightOptimalParabolic 266–312,362–409. Normalizing shift to one gives the same feasible systems, minimum squared length and common filtration. T25 supplies the extra semilinear transport used by the diagonal normalizer. The argument needs only the actual finite weights and their unit translates. I found no further material gap in these checks.
