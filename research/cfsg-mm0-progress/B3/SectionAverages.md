# B3.2 · Recovering character values from section averages

**Lemma.** Let $G$ be a finite group, $p$ a prime and $x$ a $p$-element. Suppose $C=C_G(x)$ has a normal $p'$-complement $K$, so $C/K$ is a $p$-group and $p\nmid |K|$. For an ordinary irreducible character $\chi$ of $G$ put
\[
 \lambda_\chi=\frac1{\chi(1)}
        \sum_{\substack{g\in G\\p\nmid |g|}}\chi(g).
\]
Then $\lambda_\chi$ is an integer, and
\[
 \boxed{\quad
 \frac{1}{|K|}\sum_{k\in K}\chi(xk)
     =[p\nmid\lambda_\chi]\,\chi(x).
 \quad} \tag{1}
\]
The indicator depends only on $G,p,\chi$. In particular the same selection works for every such $x$, with potentially different local complements. The selection need not be identified with any particular block label for this result.

The calculation uses the ordinary character list and exact cyclotomic operations of [v2 §27](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). It replaces the use of [principal section intertwining](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CharacterTheory/TwoRankLowerBound/PrincipalSectionIntertwining.lean) needed in the [abelian Sylow argument](AbelianSylow.md). It also supplies a special case of the [source's two-sided trace method](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/CharacterTheory/TwoRankLowerBound/TwoSidedSectionTrace.lean) directly over rational matrices.

## 1. An elementary trace calculation

Write $R=\mathbb Z_{(p)}$, the rational numbers with denominator prime to $p$. All tests on $R$ are arithmetic with reduced fractions. Let $T$ be a permutation matrix of $p$-power order and $M$ an idempotent over $R$ commuting with $T$. Assume that the entries of $M$ whose row and column indices are both fixed by $T$ are zero modulo $p$. Then
\[
                       \operatorname{tr}(TM)=0. \tag{2}
\]

To prove this, decompose the coordinate module as $U\oplus W$ with $U$ the entire span of the fixed indices. Let $i$ and $\pi$ denote inclusion and projection for $U$. For $N=1-M$ the block $\pi N i$ is the identity modulo $p$ and hence invertible in $R$ by the determinant test. The matrix
\[
                 J=N i(\pi N i)^{-1}
\]
is a section of $\pi$ commuting with the actions of $T$. Its columns replace the original $U$ basis while retaining the original $W$ basis. The new first summand is killed by $M$. In the new basis $T$ is still block diagonal and $M$ is block upper triangular with first diagonal block zero. Its remaining diagonal block is an idempotent over $R$ commuting with the remaining permutation.

All remaining cycles have length a positive power of $p$ greater than one. Take one cycle as the next $U$ and let $A=\pi M i$. The matrix $A$ commutes with its cycle shift, so it is a polynomial in that shift, determined by its first column. Modulo $p$ the shift minus the identity is nilpotent because $(X-1)^{p^j}=X^{p^j}-1$ there for a cycle of length $p^j$. Therefore $A$ or $1-A$ is invertible modulo $p$ and over $R$. Indeed the polynomial evaluated at 1 is nonzero for at least one of the two, and the remaining part is nilpotent after reduction.

Use $N=M$ or $1-M$ accordingly in the same formula for $J$. Now $M$ on the replaced summand is the identity or zero. Either way that summand contributes zero to the trace of $TM$, since its cycle has no fixed index. Iterate until no cycles remain. This proves (2) by finite block elimination. The proof only uses a chosen invertible block at each step. In particular it does not require lifting arbitrary residual decompositions.

## 2. One rational central idempotent

In the group algebra put $b=\sum_{p\nmid |g|}g$. It is central and acts on the simple character $\chi$ by $\lambda_\chi$. This scalar is rational. For example, with $n=|G|$ and $N=4n$, a substitution $\zeta_N\mapsto\zeta_N^a$ for $\gcd(a,N)=1$ sends $\chi(g)$ to $\chi(g^a)$, permuting the sum. Averaging these substitutions gives rational values because the sum of all primitive roots of any specified order is integral, by subtraction of the lower divisor orders from a geometric sum. As an eigenvalue of the integer matrix of multiplication by $b$ in the regular representation, $\lambda_\chi$ is an algebraic integer. Thus it is a rational integer.

Let $D$ be the set of these integers divisible by $p$, with 0 adjoined, and $U$ those prime to $p$, with 1 adjoined. The polynomial
\[
 h(X)=\prod_{v\in D}\left(1-
              \prod_{u\in U}\frac{X-u}{v-u}\right)
\]
has coefficients in $R$, is zero on $D$ and one on $U$. Set $e=h(b)$. This is a central idempotent, as checked on each simple module and hence on the regular module. The set of characters on which it acts as the identity is exactly $B=\{\chi:p\nmid\lambda_\chi\}$.

For elements invariant under conjugation by $x$, reduction modulo $p$ followed by retaining just the indices in $C$ preserves multiplication. To verify this at $g\in C$, partition the pairs $ab=g$ by simultaneous conjugation by $\langle x\rangle$. Terms in each orbit agree. All non-singleton orbits have size divisible by $p$, and singleton pairs have both entries in $C$. This also proves preservation of augmentation. The retained part of $b$ is the sum of all elements of $K$, since the $p'$-elements of $C$ are exactly $K$. Its augmentation is prime to $p$. Hence $\lambda_1$ is prime to $p$ and $1\in B$.

Write $f=|K|^{-1}\sum_{k\in K} k\in R[C]$. This is a central idempotent of $R[C]$. The retained reduction of $e$ is precisely $\bar f$, since that of $b$ is $|K|\bar f$, $h(0)=0$ and $h(|K|)=1\bmod p$. For the last equality note that $|K|\equiv\lambda_1\bmod p$ by the augmentation calculation and $h(\lambda_1)=1$.

## 3. Pointwise separation

Take $T$ to be conjugation by $x$ on the group basis. Denote left and right multiplication by $L$ and $R_{\mathrm{mult}}$. Consider the two idempotents
\[
 M=L_{e(1-f)}R_{\mathrm{mult},1-f},
 \qquad
 M'=L_{(1-e)f}R_{\mathrm{mult},f}.
\]
They commute with $T$ since $x$ commutes with $C$ and $e$ is central. On fixed rows and columns the reductions of both matrices are zero. Indeed the fixed indices are precisely $C$. Multiplying group elements outside $C$ on either side by elements of $C$ leaves them outside. Thus for any fixed input $g\in C$ the fixed output coordinates can be calculated using the retained reduction $\bar f$ in place of $e$. The products $\bar f(1-\bar f)$ and $(1-\bar f)\bar f$ vanish.

By (2), $\operatorname{tr}(TM)=\operatorname{tr}(TM')=0$. The ordinary column orthogonality identity gives
\[
 \operatorname{tr}(L_a R_{\mathrm{mult},b})
     =\sum_{\chi}\chi(a)\chi(b)
\]
by bilinearity, with characters extended linearly. On group elements both sides count the labels $s$ satisfying $asb=s$. Column orthogonality itself follows by inverting the square character table with the weighted orthonormality of its rows, as in §27.

Consequently
\[
 \sum_{\chi\in B}|\chi(x)-\chi(xf)|^2=0,\qquad
 \sum_{\chi\notin B}|\chi(xf)|^2=0.
\]
Here inversion of the group indices gives the cyclotomic bar, and $f$ is invariant under inversion. Each summand vanishes. One can avoid a real ordering entirely by summing over the substitutions $\zeta_N\mapsto\zeta_N^a$ for all units $a$. For any $z$ in the field the average of $z\bar z$ under these substitutions is positive for nonzero $z$. An elementary verification is as follows. Write $z=\sum_{j<N}c_j\zeta_N^j$ with rational coefficients. In the algebra $\mathbb Q[X]/(X^N-1)$ multiply $\sum_j c_jX^j$ by the rational idempotent which is one at primitive roots and zero at all others. Construct it by the Euclidean algorithm on $\Phi_N$ and $(X^N-1)/\Phi_N$. If the reduced polynomial has coefficients $d_j$, summing the product with its $X\mapsto X^{-1}$ transform over all $N$ roots gives $N\sum_j d_j^2$ by geometric sums. This equals the sum over primitive substitutions for $z\bar z$. If $z\ne0$, the reduced polynomial is nonzero. This proves the assertion over rational arithmetic and establishes (1).

## 4. Bounds for existential induction

Each eigenvalue above can be found from the character list by field arithmetic and read from its rational coordinates. There are at most $n+1$ factors of each kind in the interpolation formula. The class sums, projection, products and powers can be processed by finite arrays with $n$ group labels. In (2) at most $n+1$ coordinate changes use matrices of size at most $n$ over reduced fractions. Inverses can be computed by cofactors, using a guarded result on singular matrices. Induct on the number of processed cycles, retaining the matrix, current cycles and the trace identity. Each search and arithmetic operation after obtaining the ordinary list is primitive recursive. Products of polynomials, Euclidean division and cyclotomic substitutions use bounded degrees and finite coefficient calculations. The resulting proof uses the $\Sigma_1$ trace convention of v2 §2 and no choice of an infinite valuation ring.
