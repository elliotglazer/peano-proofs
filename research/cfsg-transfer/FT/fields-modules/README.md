# Fields and modules in the odd-order argument

**Paper results, 18 December 2026.** One can bound all the field extensions and bases in the ordinary-character construction before collecting the characters. In positive characteristic one can similarly bound a common field for composition series, including in the characteristic of the acting group. For the particular noncoherence estimate, a projection onto a subspace of codimension one gives the exact rational norm. No comparison in an ordered algebraic extension is needed in that calculation.

The two routes below have different inputs. Sections 1–4 supply finite algebra for both. Section 5 treats the [initial experiment in the predecessor plan](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R077/research/feit-thompson/README.md) at the [pinned noncoherence call](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder/OddOrderTheoremUnconditional.lean#L640-L668). Section 6 checks the uses of modular representations in the separate B1 candidate. The local hypotheses that give rise to those representations and the noncoherence inputs still have to be proved in the respective arguments.

## 1. A field quotient with bounds over the rationals

Let $D$ be a nonzero commutative unital rational algebra of dimension $a$, given by its multiplication constants and unit in a basis. We construct a field quotient by rational operations and bounded searches. This strengthens the existence argument of [CL-F1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-isigma1/local/finite-characters.md) by giving bounds on the new coefficients as well. In particular a monic polynomial of degree $s>0$ over a supplied number field $k$ has a root over an explicit extension of relative degree at most $s$. Apply the construction to $k[X]/(f)$. Every nonzero scalar in $k$ stays a unit in the nonzero quotient.

**Rational factor test.** For a polynomial of degree $m>0$ clear denominators to get $F\in\mathbb Z[X]$. Among $0,\ldots,2m$ take $m+1$ distinct arguments $j$ with $F(j)\ne0$. Try all integer values dividing the respective $F(j)$, interpolate, and test for a proper positive-degree rational factor. Every proper integral factor occurs, by uniqueness of interpolation. Rational reducibility implies such an integral factor. Indeed the product of two primitive integral polynomials is primitive since it stays nonzero modulo each prime. Clearing a rational factorization and comparing contents now gives integral factors up to distributing the content. There are at most
$$
 \bigl(2\max_j |F(j)|+1\bigr)^{m+1}
$$
trials. Minimal polynomials of individual elements of $D$ are obtained by the first linear dependence among $1,c,\ldots,c^a$. The polynomial so obtained generates the kernel of evaluation, by monic division.

**Reduction and enlargement.** Keep a subfield $\mathbb Q[b]\subseteq D$, starting at $b=0$. If it is the whole algebra, stop. Otherwise choose a basis element $c$ outside it. If the minimum polynomial of $c$ factors as $uv$ with both factors of positive degree, both $u(c)$ and $v(c)$ are nonzero and their product vanishes. The ideal $u(c)D$ is nonzero and proper. Pass to the quotient, using a basis for its image and a complementary list of vectors in $D$, and start again there. Dimension strictly decreases.

It remains to treat $c$ with irreducible minimum polynomial. Let $f,h$ be the minimum polynomials of $b,c$ and put $r=\deg f$, $s=\deg h$. There is an integer
$$
                 0\le t\le {rs\choose 2}
            \quad\text{with}\quad
         \mathbb Q[b+tc]=\mathbb Q[b,c].
$$
Here $D$ itself can have zero divisors. Work first in the free rational algebra $\mathbb Q[X,Y]/(f(X),h(Y))$ with the $rs$-element product basis. The determinant of the coordinate columns of $(X+tY)^j$, $0\le j<rs$, is a rational polynomial in $t$ of degree at most $\binom{rs}2$. It is nonzero. To see this, split $f,h$ in a **nonzero algebra** by adjoining a root through a monic quotient and dividing out the resulting linear factor, successively. The power bases preserve the unit, and the total dimension is at most $r!s!$. Since both polynomials are separable by the derivative test, their derivatives are units at every corresponding root by Bézout. Thus pairwise differences of roots of each polynomial are units, as factors of these derivatives. Evaluation on the product of their root lists is invertible by the two Vandermonde matrices. After this evaluation our determinant becomes, up to a unit, the product of the differences of the expressions $\alpha_i+t\beta_j$ on the grid. Each such difference has a unit leading coefficient, including when it is constant. The product is nonzero. This proves the rational determinant assertion. Its degree gives the claimed search interval. Map $X,Y$ to $b,c$ to obtain the equality of algebras, and test the equality by the ranks of the two power spans.

Apply the same factor test to $b+tc$. A factorization again gives a dimension decrease. Otherwise we have a subfield of strictly larger dimension, since it contains $c$. There are at most $a$ successive algebra dimensions and at most $a$ field enlargements or terminal tests per dimension. The procedure yields a field quotient with an explicit rational basis, quotient map and multiplication table. No search through all rational ideals or through isomorphism classes of fields occurs.

## 2. Common fields, invariant flags and bases

Fix a list of matrix representations of finite groups, dimensions $d_i$, over one number field or finite field $k$. We also require splitting of a finite list of monic polynomials of positive degrees $s_j$. Write
$$
 D_0=\sum_i d_i,\qquad d=\max(\{2\}\cup\{d_i\}),\qquad
 R=\Bigl(\prod_j s_j!\Bigr)d^{D_0}.
$$
There is a common extension of relative degree at most $R$ and a basis for each representation giving an invariant flag with absolutely irreducible successive factors. In characteristic zero the matrices can be made block diagonal. The same holds for each individual group whose order is invertible in the given characteristic. Zero-dimensional inputs have empty flags.

First split the prescribed polynomials by successive root adjunctions. The successive degree costs for a polynomial are at most $s_j,s_j-1,\ldots,1$ by §1, or by taking a least-degree positive monic factor over a finite field. For a finite field of size $Q$, the latter test tries at most $\sum_{i=1}^{s_j} Q^i$ polynomials. All later finite coefficient fields have size at most $|k|^R$.

Start with one block per nonzero input. At a current diagonal block $W$ of dimension $l$, compute the space of commuting endomorphisms by elimination on at most $|H|l^2$ equations in $l^2$ unknowns for its acting group $H$.

* If a nonscalar endomorphism occurs, adjoin one eigenvalue, of degree at most $l$. Its eigenspace is proper, nonzero and invariant. Refine the block by this subspace.
* If the commutant consists of scalars and $|H|$ is invertible, no further refinement over any field extension is possible. The commutant equations retain their rank, and averaging a linear projection onto a proper nonzero invariant subspace would yield a nonscalar commuting projection.
* In the remaining case the field is finite. Check for a proper nonzero invariant subspace over the present field by row bases, in at most $(l+1)(|k|^R)^{l^2}$ trials. If found, refine. Otherwise the block is simple over the present field with scalar commutant. The next paragraph shows that this suffices over every extension.

For the last assertion let $\mathcal A$ be the linear span of the representing matrices. It is an algebra with identity. For independent $v_1,\ldots,v_j$ in $W$, the tuples $(av_1,\ldots,av_j)$ for $a\in\mathcal A$ fill $W^j$. This holds for $j=1$ by simplicity. In the induction step let $I$ be the elements of $\mathcal A$ killing the first $j-1$ vectors. The subspace $Iv_j$ is invariant. If it vanished, the last coordinate would be an $\mathcal A$-linear function of the preceding $j-1$ arbitrary coordinates. On each summand that function is scalar by the commutant test. Putting $a=1$ would contradict independence. Hence $Iv_j=W$ and one can adjust the last coordinate freely. Apply this to a basis. Then $\mathcal A$ is the full matrix algebra, as is its scalar extension by the matrix units. This proves absolute simplicity without a semisimplicity assumption.

At each refinement take a basis of the subspace and extend it by scanning the old basis. In a block of a flag these are quotient coordinates, which lift using the current basis. Keeping the first subspace gives upper block triangular matrices for column vectors. When the group order is invertible, the average of the conjugates of a projection has the same image and is the identity there. Its kernel gives an invariant complement. The adapted basis and its inverse are given by elimination. Every refinement increases the total block count, bounded by $D_0$. Extending the other representations at the same time preserves all previous flags. This proves the bound.

For ordinary characters of sections of a table of size $g$, take $k=\mathbb Q$, $N=4g$, the polynomial $X^N-1$ and the regular modules of the required tables. Even allowing all tables of orders dividing $g$ one may use
$$
             D_0\le\sum_{a\mid g}a^{a^2+1},\qquad
       [F:\mathbb Q]\le N!\max(2,g)^{D_0}.
$$
This gives the simultaneous block forms in [ordinary foundations §1](../ordinary-characters/foundations.md) directly. The field $F$ is auxiliary. Once the ordinary list is proved correct, the character values use just $E=\mathbb Q[\zeta_N]$, of degree at most $N$.

**Bounds on rational entries.** Here are details to clarify the meaning of uniformity. Height of a rational is the larger of the absolute reduced numerator and positive denominator. Given inputs of height at most $H$, a rational sum, difference, product or allowed quotient has height at most $2H^2$. One can compute a primitive recursive bound for all the intermediate heights using just the dimensions, list lengths and initial height. The following recurrence is one deliberately generous choice.

Take $M\ge 16$ at least the sum of the initial description lengths in scalar entries, $D_0+\sum s_j+1$, the largest group order and $[k:\mathbb Q]R$. Use $a$ in place of the latter bound for §1 alone. Start at $H_0=\max(H,M^{10})$ and iterate $H_{i+1}=2(H_i+1)^2$ through $M^{128}$ steps. For §1 and the rational part of §2, $H_{M^{128}}$ suffices. The count concerns arithmetic operations along a chain of dependent quantities. The number of independent unsuccessful interpolation trials can be much larger.

Indeed a single quotient or current field algebra has rational dimension at most $M$. The tensor grid in the determinant proof has at most $M^2$ entries and need never be constructed when testing a proposed $t$. Powers through degree $M^2$, spans, products, basis changes, ideal images and quotients are combinations of matrix products and elimination. All systems in these constructions and the commutant test have row and column counts at most $M^4$, allowing also rational coordinates. Matrix products and pivot elimination use fewer than $M^{15}$ scalar operations per system, and even a field division by solving the rational multiplication equations costs fewer than $M^{15}$ rational operations. Building a monic quotient table uses at most $M^2$ basis products, each reduced by at most $2M$ leading terms with at most $M+1$ coefficients. In a factor test the denominator product and the integer values are obtained by at most $M^{4}$ elementary operations. Each divisor choice has height at most the corresponding integer value and a trial needs just one interpolation and monic division. A rejected trial supplies no rational input to the next one. Thus even allowing $M^{12}$ systems or polynomial operations per trial, $M^4+1$ choices of $t$, $M^2$ algebra steps per root, and rescanning every input block after each root or flag step, the displayed exponent dominates the nested bounds. This estimate concerns a supplied field and its calculated extensions. A bound depending only on the group order would of course fail for arbitrarily supplied initial rational matrices.

## 3. Realizing the irreducibles over the value field

Here is an optional descent with bounds on both temporary module dimensions and the grid of possible embeddings. It uses the integral spanning conclusion of [ordinary foundations §4](../ordinary-characters/foundations.md), which only needs the auxiliary construction. The linear-source and descent arguments are those of [CL-R2 and CL-R3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-isigma1/local/brauer-induction.md).

For a finite $p$-group $P$ every ordinary irreducible comes by induction from a linear character. A nontrivial kernel permits descent to a proper quotient and then inflation, using the subgroup preimage and the same cosets. The abelian case follows by scalarity. Otherwise take a faithful irreducible and $x\notin Z(P)$ central modulo $Z(P)$, which exists by class counting in the quotient. The abelian normal subgroup $\langle Z(P),x\rangle$ has more than one simultaneous weight, since a scalar $x$ would be central by faithfulness. The weight spaces are permuted transitively by simplicity. The stabilizer of one space is proper and acts simply on that space, since any proper nonzero invariant subspace gives a proper nonzero direct sum of translates. Taking the translates identifies the original module with the induced one. This gives the claim by induction. For an elementary group $C\times P$ with $C$ cyclic and central, the $C$-factor is scalar and the $P$-restriction is simple. Include $C$ with its scalar character in the inducing subgroup. Transitivity now expresses each ambient ordinary irreducible as an integer combination of inductions of linear characters.

Let $h=|H|$ divide $g$. Form the integer matrix of those induced characters on the $r\le h$ irreducible coordinates of $H$. It has at most $T=h2^h$ columns, with entries between 0 and $h$, and spans $\mathbb Z^r$. For $B=h!h^h$, each unit vector can be obtained with all coefficients of magnitude at most
$$
                         C=B(1+ThB).
$$
Indeed choose $r$ independent columns with determinant $\delta$, $1\le|\delta|\le B$. Reduce all other coefficients modulo $|\delta|$ into $[0,|\delta|)$, absorbing the changes in the chosen columns by the adjugate formula. The remaining right hand side has entries of magnitude at most $1+ThB$. Cramer's rule gives the bound on the chosen coefficients.

Separate positive and negative parts to write $\chi=\chi_U-\chi_V$ with $U,V$ of dimensions at most $ThC$ over $E_0=\mathbb Q[\zeta_{\exp H}]\subseteq E$. The coset matrices have entries zero or roots of unity. Over $F$ a copy of $V$ embeds in $U$ by multiplicities. A basis of $\operatorname{Hom}_H(V,U)$ over $E_0$ stays a basis under extension, by the unchanged pivot equations. Put $v=\dim V$. Some $v$-row minor of a combination of the basis maps is a nonzero polynomial of total degree at most $v$. A nonzero value occurs on the grid $\{0,\ldots,v\}$ in each variable, by successive univariate interpolation. At most $(v+1)^{v\dim U}$ trials therefore suffice. If $v=0$ simply use $U$. Otherwise split off the image over $E_0$ by averaging the projection. Its complementary kernel realizes $\chi$ over $E_0$. The same rational height rule applies to the new linear systems on substituting these enlarged dimensions and input heights. The grid trials are independent.

This does not infer realization over a smaller field from rational character values alone. The integral combination and the independent embedding step supply the extra information.

## 4. Scalar comparisons and the two character lattices

Use $g=|G|$, $N=4g$, $E=\mathbb Q[\zeta_N]$, $O=\mathbb Z[\zeta_N]$. Write $\bar z$ for inversion of the root, $r=[E:\mathbb Q]$, and
$$
 [f,h]_L=\frac1{|L|}\sum_{x\in L} f(x)\overline{h(x)},\qquad
       \ell(z)=\frac{\operatorname{Tr}_{E/\mathbb Q}(z\bar z)}r .
$$
By [ordinary foundations §§2–3](../ordinary-characters/foundations.md), the first expression on virtual characters is the integer dot product in ordinary irreducible coordinates. Over $E$ it is linear in the first variable and conjugate linear in the second. Coefficient extraction and the adjunction of packet extension to averaging are identities of this form over $E$. Replacing it by its normalized trace before extracting arbitrary coefficients could lose information.

For inequalities one can apply normalized trace after an identity of field pairings. Here is why this gives all the necessary positivity. Isolate the primitive factor in $\mathbb Q[X]/(X^N-1)$ by the idempotent $P$ equal to 1 there and 0 on the other factors, using polynomial Bézout. Then $\bar P=P$. The constant term of $(Pz)\overline{(Pz)}$ is the sum of the squares of the rational coefficients of $Pz$ in powers of $X$ below $N$. The sum of its evaluations at all $N$ roots is $N$ times this constant term. Only the primitive evaluations contribute, giving $r\ell(z)$. This proves positivity and definiteness. For a nonzero $z\in O$ one even has $\ell(z)\ge1$. Indeed in any rational orthogonal basis $e_i$ for this form set $a_i=\ell(ze_i)/\ell(e_i)$. Their sum is $\operatorname{tr}(M_{\bar z}M_z)=r\ell(z)$ since multiplication by $\bar z$ is adjoint to multiplication by $z$. Orthogonalization of the $ze_i$ can only decrease their lengths, so their Gram determinant gives $\prod a_i\ge\det(M_z)^2\ge1$, using the integral power basis. Replacing $a<1<b$ by $1,ab$ decreases the sum by $(1-a)(b-1)$ and preserves the product. In at most $r$ steps all entries are at least 1. This proves the claim using rational arithmetic alone. In particular a nonzero character value contributes at least 1 to the **averaged** squared length, even where a bound in a single embedding has not been shown.

There are two types of maps in the [noncoherence statement](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L124-L159) and its proof. The following checks are a specialization of [CL-F7](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-isigma1/local/finite-characters.md).

1. An additive isometry $\nu$ on the integer span of induced characters $f_i$ is determined by the integer coordinates of their images $v_i$. Each $d_i=f_i(1)$ satisfies $0<d_i\le g$ here. Since $[f_i,f_i]\le d_i^2$ by the nonnegative multiplicities, entries of $v_i$ are between $-g$ and $g$. There are at most $g$ generators and $g$ ambient coordinates. Thus at most $(2g+1)^{g^2}$ candidate lists suffice. Equality of Gram matrices ensures that every integral relation is respected, by taking its squared length. For agreement on degree zero test $d_1v_i-d_i v_1=\tau(d_1f_i-d_i f_1)$ on the generators. For any degree-zero combination sum with the same coefficients and cancel $d_1$. These differences need only span on passage to the field. If the family is empty there is nothing to test.
2. A linear isometry on the full class space sending virtual characters to virtual characters must send each irreducible to a signed irreducible, by the integral squared norm 1. The images determine an $E$-linear map and all isometry equations are tested on the basis. The condition of equality with induction on functions supported on a given union of classes is tested on the corresponding indicators. If a domain is given by linear equations instead, solve for its basis by elimination. Ranks and bases of solutions are unchanged under scalar extension. In particular an arbitrary candidate over a larger coefficient field with the prescribed virtual images cannot add a new possibility in this test.

These reductions leave open whether prescribed isometries exist. In particular the finite search bound alone proves no noncoherence assertion.

## 5. The two uses in the noncoherence proof

Use $K\triangleleft M\le G$, $h=|K|$, $e=[M:K]=|A|$ and $B$ the opposite cyclic factor. In the application $K=M'$, $A=W_1$ and $B=W_2$. The [source argument](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIIIToVInducedFamilyNoncoherence.lean#L49-L74) uses the partner in two ways.

### 5.1. The crossed sums

Suppose an array $\eta_{ij}$ is orthonormal, and the signed irreducibles $\rho,\lambda$ are orthogonal to the array. Let $D_1,D_2$ be disjoint sets supporting respectively $\rho-\bar\rho,\lambda-\bar\lambda$, with $\lambda\ne\bar\lambda$. Then $[\rho,\lambda]=0$. Otherwise the signed irreducibles agree up to sign and their differences have the same nonempty support. For signs $\delta,\epsilon$ and any $c\in E$ it follows that
$$
 \left[\delta\sum_i\eta_{i j_0}-c\rho,\,
       \epsilon\sum_j\eta_{i_0 j}-\lambda\right]_G=\delta\epsilon .
$$
The only contribution is the common cell. Thus these two functions cannot respectively be supported on $D_1,D_2$. This is exactly the [crossed-array contradiction](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/CoherentRowColumnDisjointDadeSupport.lean#L76-L108) in the [nonfree case](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIIIToVCoherenceFrobeniusPartner.lean#L105-L172), where $c$ is an integer. The construction of the supported rows and columns and disjointness of the two sets are inputs.

### 5.2. The principal column at coprime orders

Take a cyclic product $W=A\times B$ with both orders odd and greater than one. Suppose $\omega$ is a linear isometry on its class space carrying virtual characters to virtual characters, taking the principal character to $1_G$, and agreeing with induction for functions supported on $A^\# B^\#$. Put $\eta_{ij}=\omega(\alpha_i\beta_j)$ for the powers of fixed generating linear characters. The signed irreducibles in this array are distinct even up to sign by orthogonality. For $i,j\ne0$ we have
$$
 \operatorname{Ind}_W^G((\alpha_i-1)(\beta_j-1))-1_G
                      = \eta_{ij}-\eta_{i0}-\eta_{0j}.
$$
Intersect the signed constituents in two triples along a fixed row and two distinct nonprincipal columns. Only $-\eta_{i0}$ survives. Intersect along a column to recover $-\eta_{0j}$. There are at least two choices in each direction. Thus the entire array is determined. For a unit $a\bmod N$ the root change $\sigma_a$ permutes the ordinary irreducibles, preserves signs, and carries the left side to the triple at $(ai,aj)$. This proves
$$
                           \sigma_a(\eta_{ij})=\eta_{ai,aj}
$$
without assuming equivariance of an arbitrary isometry.

Let $x\in G$ and $(|x|,e)=1$. For each unit $a\bmod N$, choose a unit $b\bmod N$ congruent to $a$ modulo $|x|$ and to $1$ modulo $e$. On each prime power dividing $N$ take the residue of $a$ if its prime divides $|x|$, and $1$ otherwise. All values at $x$ are integral sums of $|x|$-th roots, so $\sigma_a$ and $\sigma_b$ have the same action there. But $\sigma_b$ fixes each $\eta_{i0}$. Hence $\eta_{i0}(x)$ is fixed by all root changes and is in $O\cap\mathbb Q=\mathbb Z$. Inverse indices pair with equal values, and the principal value is 1. This gives the precise [odd-integer column evaluation](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/PrincipalCyclicTIAxisOddSum.lean#L38-L118)
$$
                         C_0(x)=\sum_i\eta_{i0}(x)\in 1+2\mathbb Z.
$$
The same proof with the axes interchanged applies to the last estimate of the candidate's one-inner argument, including composite cyclic orders.

### 5.3. The exact inverse norm over the rationals

Let $\mathcal A$ be the $E$-space of $M$-class functions supported on $K^\#$. Let $\tau$ be the [packet isometry](../coherence/dade.md) on that space, with packet union $\Delta$, carrying all virtual characters in $\mathcal A$ to virtual characters. Write
$$
 P=\operatorname{Ind}_K^M1_K=e\,1_K^{\rm set},\qquad
 \Lambda=\sum_{\theta\in\operatorname{Irr}(K),\,\theta\ne1}
                  \mathbb Z\,\operatorname{Ind}_K^M\theta ,
$$
where $1_K^{\rm set}$ denotes the indicator of the subset $K$ in $M$. Suppose $\zeta\in\Lambda$ is irreducible of degree $e$ and $\nu$ is an additive isometry on $\Lambda$ agreeing with $\tau$ on degree zero. Put $Y=\nu\zeta$. Let $y\in\mathcal A$ be the packet average of $Y$. Thus $[y,f]_M=[Y,\tau f]_G$ by the packet count. Equivalently take the orthogonal projection onto the span of the packet indicators and read off its values. No existence theorem for operators on arbitrary spaces enters.

We claim
$$
     y=1_{K^\#}\zeta+c\,1_{K^\#},\qquad c\in\mathbb Z .
$$
Indeed the $E$-span of the degree-zero members of $\Lambda$ is precisely
$$
        \mathcal U=\{f\in\mathcal A:\sum_{x\in K}f(x)=0\}.
$$
One containment follows from the sum of each nonprincipal induced character over $K$. Conversely for $f\in\mathcal U$, restriction to $K$ has zero principal coefficient and $\operatorname{Ind}_K^M\operatorname{Res}_K f=e f$. The degree-zero kernel in this span is generated over $E$ by the integral pivot differences of §4. For such a difference $f$, coherence gives $[y,f]_M=[\zeta,f]_M$. By linearity in the first variable and conjugate linearity in the second this holds on $\mathcal U$. Its orthogonal complement in $\mathcal A$ is the span of $1_{K^\#}$. To see this subtract the mean on $K^\#$ and pair the residual member of $\mathcal U$ with itself. This proves the claimed form.

Now $\beta=P-\zeta$ is virtual and supported on $K^\#$. We have $[\zeta,P]_M=0$ by reciprocity and $[1_{K^\#},\beta]_M=1$ by summation. Therefore
$$
                        [Y,\tau\beta]_G=-1+c\in\mathbb Z .
$$
This step uses integrality of the packet map at $\beta$, which need not be in $\Lambda$. Expanding the squared norm gives
$$
   [y,y]_M
       =1-\frac eh+\frac{c^2(h-1)/e-2c}{h}.
$$
Indeed deleting the identity costs $e/h$, the sum of $\zeta$ on $K^\#$ is $-e$, and $\|1_{K^\#}\|^2=(h-1)/(eh)$. This is the [integer-parameter norm formula](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/DadeIntegerParameterNormBounds.lean#L63-L81). If $h\ge2e+1$, then $c^2(h-1)/e-2c\ge 2c(c-1)\ge0$.

For the remaining inequality suppose
$$
                              Y(x)=C_0(x)\quad (x\notin\Delta).
$$
This is the [principal-column input](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/CoherentReferenceImageOddNonzeroOffCore.lean#L88-L112). It suffices to know $\tau\beta=C_0-Y$. Set $J=\{x\notin\Delta:(|x|,e)>1\}$. The packet extension of $y$ is the orthogonal projection of $1_\Delta Y$ onto $\tau\mathcal A$. Applying normalized trace to the nonnegative squared residual gives
$$
 1-\frac eh \le [y,y]_M
       \le \frac1g\sum_{x\in\Delta}\ell(Y(x))
       \le \frac{h-1}{eh}+\frac{|J|}{g}.
$$
For the last step $[Y,Y]_G=1$, each $x$ off $\Delta\cup J$ contributes at least 1 by §5.2, and $|\Delta|/g=(h-1)/(eh)$ by applying the packet isometry to the indicator. This gives the exact [strict inequality used at the source call](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/CoprimeValueBoundInverseDadeNorm.lean#L163-L228)
$$
                        1-\frac{|J|}{g}-\frac1e<\frac eh.
$$
The [single regular-character argument](../FrobeniusPartner.md) suffices for the terminal contradiction with weaker demands on the inverse map. The present proof also recovers the source norm and pinpoints the extra integrality used. Neither argument derives the principal-column input just from agreement on degree zero.

### 5.4. Stronger conclusion with the three-character identity

The [three-character calculation §§2–3](../alternative-proof/three-characters.md) supplies precisely $\tau\beta=C_0-Y$ with $Y$ outside the [signed array of the coherence proof](../coherence/README.md). In this situation $c=1+[Y,C_0-Y]_G=0$. Thus $y=1_{K^\#}\zeta$. Moreover $C_0$ is integer-valued on **all** of $G$, since each root change permutes its summands. Its packet average is $e$ on every class in $K^\#$ by applying the adjoint to $C_0=Y+\tau\beta$. Consequently
$$
 \frac1g\sum_{x\notin\Delta}C_0(x)^2
   +\frac1g\sum_{x\in\Delta}(C_0(x)-e)^2
     = e-\frac{e^2(h-1)}{eh}=\frac eh .
$$
In fact the left side is the squared length of $C_0-e1_\Delta$, the residual after orthogonal projection. The fraction of elements outside $\Delta$ of order coprime to $e$ is therefore at most $e/h$ directly.

There is also no remaining choice of the coherent map on the full lattice. For $f\in\Lambda$ put $a=f(1)/e\in\mathbb Z$. Then $f-a\zeta$ has degree zero. It follows that
$$
              \nu f=\tau(f-aP)+a C_0 .
$$
This uniquely specifies any candidate under the signed-array and three-character hypotheses, without putting $P$ in the domain of $\nu$. The equality for the inverse projection used the full family to span $\mathcal U$. On only three generators one may instead use the projection onto the column sums in [three characters §4](../alternative-proof/three-characters.md).

## 6. Positive-characteristic calls in the B1 candidate

The filenames below identify the separate local B1 manuscript of 18 December. The mathematical assertions needed at the field interfaces are included here. The use of the same letters for different primes is local to each paragraph.

### 6.1. A common splitting field for the weights

In characteristic $s$ take $m$ prime to $s$. The $m$-th roots split over an extension of $\mathbb F_s$ of degree at most $m$. For $m=1$ use the base field. Otherwise start with the finite extension of §2, where the $m$ roots are distinct. Their group is cyclic. Indeed a finite abelian group has an element of order its exponent, by multiplying suitable powers of elements with maximal primary orders. In a field the polynomial root bound forces the exponent to equal the group size. For a primitive $m$-th root $\xi$, the orbit under $z\mapsto z^s$ has length $d=\operatorname{ord}_m(s)\le m$. The product of $X-\xi^{s^j}$ over that orbit has coefficients fixed by the power map, hence in $\mathbb F_s$ by the root bound on $X^s-X$. Conversely any polynomial over $\mathbb F_s$ vanishing at $\xi$ vanishes on the orbit. This proves the degree statement, and the smaller field generated by $\xi$ contains every $m$-th root. One can select its polynomial directly among the monic irreducibles of degree at most $m$, testing the order of the residue of $X$.

For abelian groups on sections of a fixed table of order $g$ take $m$ to be the part of $g$ prime to $s$ when the acting exponents divide it. This single choice works on all layers at $s$ and has field size at most $s^g$. For an auxiliary group whose exponent is given separately use that exponent or the least common multiple of the relevant prime-to-$s$ exponents. No eigenvectors in different characteristics are ever identified.

Each operator killed by $X^m-1$ splits by the interpolation projections onto the root spaces. For commuting operators multiply the projections, or successively restrict to the invariant spaces already found. The nonzero simultaneous spaces are indexed by homomorphisms $\lambda$ to the $m$-th roots, called weights. In dimension $l$ at most $l$ weights occur. An intertwiner preserves weight labels, duality inverts them, and tensor products multiply them. This applies to bilinear maps by linear extension to the tensor product. Intersections, sums, images, kernels and quotients of invariant subspaces respect the weight decomposition by the same projections. No new weight can occur on a subquotient.

For a matrix over $\mathbb F_s$, the rank and kernel basis are unchanged by extension, by the same elimination. Hence a nonzero common fixed space detected after extension has a nonzero vector already over the base. A sum of fixed spaces spanning after extension spans before extension by the combined rank test. A particular weight line need not descend. For a subspace invariant under coordinate Frobenius, its reduced row basis is fixed by uniqueness of the reduced form, hence has entries in $\mathbb F_s$. This gives descent of Frobenius-stable sums or flags. A base-field representation that becomes irreducible after extension is irreducible already, since any proper nonzero invariant subspace extends.

These are the operations on elementary abelian layers in the B1 papers on plane action, the prime core, the $\sigma$-core, the cyclic pair and the noncovering argument. For example a nonprincipal weight of an elementary plane has a line as kernel, and the trivial weight is fixed by every line. This proves both generation by line fixed spaces and the multiplicity count in the plane order formula on a single layer. Passing to a solvable group uses the separate fixed-coset lifting lemma for a coprime action. In dimension two a nonscalar semisimple matrix has its two distinct eigenvalues over at most the quadratic extension. An odd-order group permuting the two lines fixes both, since the permutation image divides two. This is the eigenline step of the small solvable quotient and cyclic-pair arguments.

### 6.2. Cyclic orbits, fixed lines and the two characteristics

Suppose $D$ is abelian of order prime to $s$ and $B=\langle b\rangle$ normalizes $D$, with $[D,a]=D$ for every nonidentity $a\in B$. Every nontrivial weight has trivial stabilizer in $B$ since an invariant weight kills the differences. On an orbit of $|B|$ distinct weight spaces of common dimension $u$, the $B$-fixed space has dimension $u$. The isomorphism is projection to one summand with inverse $v\mapsto\sum_{i=0}^{|B|-1}b^iv$. For a subgroup of order $k$ the fixed dimension on that orbit is $u|B|/k$. The computation uses the disjoint summands and $b^{|B|}=1$. It does not divide by the orbit length.

In the cyclic pair and configuration arguments all nonidentity elements of $B$ have the same fixed space on a layer, of dimension at most one by coprime lifting from a cyclic subgroup. If a nontrivial weight occurs, the computation forces $|B|$ prime, a single moving orbit, and multiplicity one. That summand is irreducible over the splitting field for $D\rtimes B$ since any invariant subspace is a sum of some of its weight lines and $B$ is transitive. It descends as $[V,D]$, the image of differences, complementary to $C_V(D)$ by the $D$-average. For $|B|$ invertible on $V$, the fixed lines of $B$ on this summand and its dual pair nontrivially. Indeed a functional on the fixed line extends by applying the averaging projection first. This supplies the base-field functional used to form the ordinary linear character in the one-inner argument. The character uses a primitive $s$-th root in characteristic zero on the additive labels.

For the common orbit across the lower $r$-central layers in configuration §2, take the same coefficient field on all layers. Where two consecutive layers both have moving summands, the $r$-power map is equivariant and nonzero on their fixed lines by the cyclic fixed subgroup. Its restriction is an isomorphism of the moving summands by irreducibility. When the preceding layer has trivial $D$-action, powers give only trivial weights and the commutator map from that layer and the first can give only first-layer weights. Thus all moving labels lie in the first orbit. No two are inverse since an element taking one to its inverse has square in its stabilizer and the orders are odd. The bilinear commutator calculation therefore excludes trivial output weights whenever both sources have moving labels only. This works also on invariant elementary sections by intersecting the layer series with their numerator and projecting modulo their denominator. The successive factors are subquotients of the original layers.

In the length-one argument §3, $K$ is elementary abelian of order a power of $r$, and its action on $V$ is split in characteristic $p\ne r$. To label the resulting weights take a primitive $r$-th root $\xi$ in the splitting field of characteristic $p$. The label of $\lambda$ is the unique linear functional $l:K\to\mathbb F_r$ with $\lambda(a)=\xi^{l(a)}$. This correspondence is equivariant for precomposition. One then studies the labeled elements $l$ in $K^*$ by extending **that** space in characteristic $r$ to split the central $p$-group acting on it. A nonzero $x$-fixed label has nonzero projections onto all the lines of a single transitive orbit of weight lines, since the zero components form an invariant subset. If the central group is faithful, its stabilizer on that label is trivial. This establishes the change of characteristic used there without any field homomorphism between the two coefficient fields.

### 6.3. Scalar normalization and multiplicities

The nonabelian case of length-one §1 uses a central weight of an exponent-$r$ group $D$ with $D'=Z(D)$, in characteristic $p\ne r$. An element $x$ of prime order $q$, prime to $pr$, fixes $D'$ pointwise and acts irreducibly and nontrivially on $D/D'$. For a nontrivial central weight occurring there, the commutator pairing on $D/D'$ is nonzero and has invariant radical, hence is nondegenerate. Identify the roots of order $r$ with additive $\mathbb F_r$ as above. Successively taking a pair with nonzero pairing and passing to its perpendicular gives a maximal totally isotropic subspace equal to its perpendicular. Let $B$ be the preimage in $D$ and $d=[D:B]=|B/D'|$.

On the chosen central space the $B$-operators commute, since $[B,B]$ acts trivially. A $B$-weight there has stabilizer $B$ in $D$ by the perpendicular calculation. Its $d$ conjugates exhaust the possible extensions of the central character, since the ratio of any two is a character of $B/D'$. Starting with a line in one weight space, its translates form an irreducible module $W$ of dimension $d$ by the distinct weight lines. Commuting endomorphisms are scalar and matching one vector of a given weight and its translates identifies any two such modules. Taking a basis in one weight space decomposes the full central space into copies of $W$.

Twisting $W$ by $x$ preserves the central weight, so an intertwining matrix $T$ implements $x$ and satisfies $T^q=cI$. In fact no further field adjunction is needed. Since $(d,q)=1$ choose $ud+vq=1$. Then
$$
                (\det(T)^u c^v)^q=c^{du+qv}=c.
$$
Divide $T$ by this scalar. The operator $f\mapsto x fT^{-1}$ on equivariant maps from $W$ to the central space has order dividing $q$, and the same splitting field contains all its eigenvalues. A nonzero eigenvector is an injective map, so on its image $x$ acts as a $q$-th root times $T$.

The $d^2$ matrices representing coset representatives of $D'$ have distinct conjugation weights by nondegeneracy, so form a basis of $\operatorname{End}(W)$. Select them in $x$-orbits apart from the identity. Conjugation by $T$ permutes this basis with one fixed element and $b=(d^2-1)/q$ cycles of length $q$. Each cycle contributes one dimension for each $q$-th root. Comparing with matrix units in an eigenbasis for $T$ gives, for multiplicities $m_i$ indexed modulo $q$,
$$
       \sum_i m_i^2=b+1,\qquad
       \sum_i m_i m_{i+j}=b\quad (j\not\equiv0\bmod q).
$$
These are equalities of dimensions as integers. A modular trace would give only congruences. The sum of the squares of the differences is 2, so any two multiplicities differ by at most one. If any were zero, $1<d\le q-1$, contrary to $q\mid d^2-1$ and $d,q$ odd. Hence $x$ has a fixed vector, and rank descent gives the same assertion on the original space. Compare the [prime-length source application](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Local/PrimeCentralizerCommutatorPrimeLength.lean).

The separate characteristic-three normalizer argument in B2 uses $T^3=cI$ in characteristic three. There cubing is bijective on a finite field by injectivity, and a cycle of length three contributes rank one to $(U-1)^2=I+U+U^2$. This case does not use distinct third roots. For the rank-two Sylow argument in B4 the trace of an averaging projection determines its rank because the dimension is at most two and the characteristic is odd. Neither shortcut is used in the preceding calculation for general dimensions.

### 6.4. Quadratic and scalar actions

For a cyclic action of order $n$ prime to $q$ which is free off zero, each eigenvalue of a generator has exact order $n$. Otherwise a nonidentity power fixes a vector after splitting, hence before splitting by rank. Thus each irreducible factor over $\mathbb F_q$ has dimension $\operatorname{ord}_n(q)$ by §6.1. This supplies both branches in centralizer packets §§3–4. If $n\nmid q^2-1$, the dimension is at least three. If $n\mid q^2-1$ but $n\nmid q-1$, it is two. A module of order $q^2$ as an abelian section in the latter case must be elementary abelian, since a cyclic group of order $q^2$ has an invariant section of order $q$. The exterior square of the resulting plane has dimension one and cannot surject onto any nonzero section of the same free action. In ordinary §3 the corresponding nonsplit plane has eigenvalues $\lambda,\lambda^q$. A prime divisor $l$ of both the acting order and $q-1$ gives a power of order $l$ with equal eigenvalues, hence a scalar by diagonalizability. The no-line-stabilizer assumption excludes this. For odd acting order dividing $(q-1)(q+1)$ the remaining primes then give divisibility by $q+1$.

In the paired-field argument let $V$ have prime dimension $q$ over $\mathbb F_p$, with nontrivial faithful abelian $p'$-group $D$ normalized by a group $B$ of prime order $q$ acting freely on $D^\#$. Suppose $V$ is irreducible for $D\rtimes B$. Split $V$ over the **base** into simple $D$-summands by averaging projections. The sums of isomorphic summands are intrinsic by projecting a simple module to the summands and testing kernels and images. They are permuted transitively by $B$. If there are $q$, each is a line and the product of their weights is trivial since it is $B$-invariant and $[D,B]=D$. Any $q-1$ coordinates distinguish elements. If there is one, the simple dimension divides $q$. Dimension one would make $D$ scalar, contradicting faithfulness and the free action. Thus $V$ is simple for $D$.

In this last case $\mathbb F_p[D]$ in the matrix algebra is a field. Any nonzero member has invariant proper kernel, hence is invertible, and its inverse lies in the algebra by taking powers. Evaluation at a prescribed nonzero vector identifies the additive field with $V$, by injectivity and simplicity. The field has order $p^q$, the matrices of $D$ act by multiplication, and $D\cap\mathbb F_p^\times=1$ by the action of $B$. A nonidentity scalar minus $1$ is invertible, so every nonzero functional has trivial $D$-stabilizer. These facts use no ordering of $p,q$, which is important for both orientations of the witness count. The later double-norm obstruction is a separate [finite-field calculation](../final-contradiction/Field.md).

For one-inner §5 the full scalar order is $m=1+r+\cdots+r^{q-1}$. A generator has distinct conjugates with exponents $r^i$, $0\le i<q$, by §6.1 and $m>r^{q-1}$. On the exterior square the exponents are $r^i+r^j$, $i<j$. For $q\ge3$ these lie strictly between 0 and $m$ and differ from every $r^k$ by base-$r$ digits. The same exclusion holds on its quotients. This proves both absence of a trivial weight and vanishing of the equivariant power map from the original module. All module dimensions here are bounded by the group order, and the tensor and matrix spaces used on them have dimensions at most its square.

## 7. Induction and scope

The [arithmetic convention](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0/parts/02-arithmetic.tex) allows induction on existence of the initial part of a finite list with its arithmetic verification. In §1 the two monotone quantities are the descending algebra dimension and, between decreases, the ascending subfield dimension. Both are bounded by the initial dimension. In §2 the invariant records the current field, basis changes, nonempty block sizes and the verified subspaces. Absolute simplicity is certified at the end by the commuting equations and either averaging or the full matrix span. In §3 the induction on $p$-groups can be over the list of tables of orders dividing $g$ with their precomputed ordinary characters. In §§4–6 the traversals use finite power bases, matrices, masks, or integer irreducible coordinates. Each finite search is bounded before it begins. The existence of a checked prefix with all intermediate calculations is existential, so these are inductions in $I\Sigma_1$.

In particular the field substitutions here require neither a general reflection principle for a proof assistant nor an induction hypothesis quantifying over all coefficient fields. The two character inputs used in §5 come from the [coherence argument](../coherence/README.md) and [three-character calculation](../alternative-proof/three-characters.md) under their stated local assumptions. The checks in §6 address scalar operations in the alternative B1 candidate. They are not a verification of the underlying subgroup structure, partner construction, or the entire odd-order theorem.
