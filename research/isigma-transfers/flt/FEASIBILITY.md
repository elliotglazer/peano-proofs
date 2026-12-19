# Fermat's Last Theorem with $\Sigma_1$ induction

## Assessment

The promising route uses the radical inequality in [Theorem 1.1 of the newer $abc$ paper][abc], specialized at $N=3$, and the finite proof construction in [§§7–9 of the FLT paper][box]. I estimate **two to six focused researcher-days** for a mathematical transfer argument and an initial audit, assuming the comparison theorem of the existing $I\Sigma_1$ paper can be cited as proved there. Confidence is moderate. The main uncertainty is the uniform treatment of the auxiliary prime in $abc$ and the induction required along its paths of rational changes of coordinates. This estimate excludes machine formalization, an independent audit of the comparison theorem and any attempt to print the finite proof. This is a feasibility assessment. I have not established the full transfer.

The competing direct proof uses a height comparison on one rational row, followed by the triangle calculation in [FLT §§5–6][direct]. Its [height paper][height] treats tables by arithmetic comprehension and full induction, with additional arguments involving limits of moments and simultaneous comparisons of several arrays. A separate descent of that comparison to weak arithmetic would be substantially more work. Neither route gives evidence for a lower bound on the necessary induction.

## The precise reduction

The target is the universal assertion $x^m+y^m\ne z^m$ for all positive $x,y,z$ and $m\ge3$. One can quantify universally also over computation records for the three powers and exclude a successful equality. Checking a proposed record is bounded and $I\Sigma_1$ proves existence and uniqueness of the outputs. The corresponding assertion for the radical, computed by trial division, admits the same treatment. Define $T_0(t)=t$ and $T_{j+1}(t)=2^{T_j(t)}$. Set $D=T_3(1094)$ and $K=2^D$. The one estimate needed is

$$
a+b=c,\quad a,b>0,\quad \gcd(a,b)=1
\quad\Longrightarrow\quad
c\le K\quad\text{or}\quad c^2\le\operatorname{rad}(abc)^3.
$$

Here $1094=168\cdot3+590$. The older cutoff in FLT can be replaced because [Proposition 7.1][reduce] is stated for general $D$.

* For exponents divisible by three or four use [FLT Lemma 3.1][small]. The signed cube descent minimizes the absolute product of the three nonzero bases, which bounds every base. In the Eisenstein ring the identity $4N(u+v\omega)=(2u-v)^2+3v^2$ and its symmetric version bound each coordinate in a factorization of a fixed nonzero element. One can test irreducibility by bounded search. A nonunit split strictly decreases the norm of each child and a factor list has length bounded by the starting norm. Euclidean division decreases the norm, and one can carry Bézout coefficients in its finite trace. Matching prime factors and cancellation then require only induction on the length of coded lists. The fourth-power descent minimizes $c$ in $a^4+b^4=c^2$, again with bounded bases.
* Otherwise reduce to a prime exponent $r\ge5$ and take the least largest base $Z$ in $X^r+Y^r=Z^r$. Cancellation gives coprimality. Since $\operatorname{rad}(X^rY^rZ^r)^3\le(XYZ)^3<Z^9<Z^{2r}$, we get $2^r\le Z^r\le K$. Thus $r\le D$ and $X,Y,Z\le K$.
* The remaining bounded assertion concerns **one closed numeral box**. Externally [Wiles, Theorem 0.5](https://wstein.org/edu/Spring2003/21n/papers/Wiles%2CModular_Elliptic_Curves_and_Fermats_Last_Theorem.pdf#page=6) applied to $(X,Y,-Z)$ proves that every relevant leaf succeeds. The [finite proof generator][generator] uses numeral computation and case splits, which already give an $I\Sigma_1$ proof for this particular box. This is a metamathematical use of Wiles to establish success of an infeasibly large generator. No internal modularity theorem or reflection principle enters. Merely proving that some unspecified cutoff exists internally would leave a gap here.

## The comparison already available

Work in $\mathcal T=\mathsf{WKL}_0+\mathsf B\Sigma^0_2$ with set parameters. The [conservation argument][logic], based on [Avigad, Theorems 2.6 and 3.1](https://www.andrew.cmu.edu/user/avigad/Papers/omegasubmodels.pdf), applies to the resulting first-order $\Pi^0_2$ assertion and hence to our universal coding. The crucial task is to prove the fixed-$N$ estimate in $\mathcal T$. Its syntactic complexity alone gives no transfer from PA.

Replace the strong table construction in $abc$ §2 and the proof of [Lemma 7.1][price] with [Theorem 12.1 of the $I\Sigma_1$ ERH paper][adelic]. Take $F=\mathbb Q$, so each local weight is one. The theorem supplies one geometric price $\mathcal H$ and, for each charge $\theta$, nonzero tensor $Y$ and finite set $S$ including its denominators, prices $P_v$ satisfying

$$
P_v(Z)\le\mathcal H(Z)+\theta\log F_v(Z),\qquad
0\le\sum_{v\in S}(P_v(Y)-\mathcal H(Y))+\theta\log F_\infty(Y).
$$

The upper estimate holds for every nonzero $Z$ with these same prices. The lower estimate is needed only at $Y$. The finite-place maximum, Euclidean norm at infinity, half-perimeter direct sum law and [joint convexity][laws] agree with the application. This uses an intermediate theorem and is independent of any conclusion about zeros. The further residue inequality in Theorem 12.1 is one-sided and would not by itself give the required approximation.

## First test of uniformity

Allow four to eight hours first for [Lemma 7.3][prime] through the [last contradiction of §8][gap]. Write $p$ for the auxiliary prime. For $N=3$, the Witt length $s=4096$, the number of channels $n=k^{20}$, $X=nB$ and $m_*=\lceil e^{100X}\rceil$ are fixed. The input height and matrix dimensions remain unbounded.

1. Freeze the integer data. The [four prescribed arrays][four] are $U,W_*,X_{m_*},X_{m_*-1}$. Use their tensor product for $Y$. Fix width and entry bounds $W',p^{D'}$ before choosing $p$, possible since the varying dimensions satisfy $b\le d_V\le(1+L_0 q p^{s-1})^{W_0}$. Set $\theta=W'D'+2$.
2. At sufficiently large primes each factor is integral with a unit entry. Choose more than $\theta\sum_v\log^+ F_v(Y)/\epsilon$ such primes, adjoining denominator places to $S$. The gaps $\mathcal H-P_p$ on the factors are nonnegative and add to the gap on their product. Summing and using the comparison gives one prime with every gap at most $\epsilon$. The [actual certificates][cert] exist at every sufficiently large prime. Thus a finite Euclidean construction of primes above the threshold suffices, without a choice principle for arbitrary unbounded arithmetic families.
3. Two integral lifts of a nonzero residue array differ by a tensor of price at most $-2\log p$. The ambiguity is at most $W'\log(1+p^{-1/W'})$, below $\epsilon$ for $p>(W'/\epsilon)^{W'}$. Width zero is exact. This gives $2\epsilon$ on each initial array. In the copying argument take powers at the unrestricted rational price at fixed $p$. Both successive errors can be bounded at finite copy counts, first choosing the outer count to suppress the extra wire cost and then the inner count to suppress the logarithmic term.
4. The decisive check is an integer error bound $C\epsilon$ with $C$ fixed before $p$. Count a simultaneous restriction or direct sum as one operation, irrespective of its matrix size. Tensor products add the incoming coefficients and a soft sum takes their maximum, with one lift ambiguity for a nonzero output. Expand the rank, copying and rectangle bounds into these comparisons. Check that no iteration over $b$ or $d_V$ incurs separate charges. The common term $Z$ of §8, including its dependence on $p$, cancels before the strict numerical gap is used. Then choose $\epsilon$ from that gap and $C$. A count obtained only after $p$ is known would invalidate this argument.

## Remaining induction checks

For the [paths in §6][grid] with $L_*\ge1$, $r_0=1+1/(8s)$ and $r_0^jL_*\le20H$, Bernoulli's inequality gives $j\le160s\lceil H\rceil$. Prepare the candidate grid and answer all strict comparisons on each predetermined finite list simultaneously by maximizing the number with positive witnesses, as in [ERH §2][logic]. Obtain floors and ceilings in a fixed number of such stages. The path itself should then be a finite trace of rational matrices and permutations with the accumulated costs checked by geometric sums. The issue is avoiding successive induction on existence of a new real comparison table.

For the [polarization induction][polar] and [auxiliary elimination][aux], record polynomial identities by coefficient lists, including explicit witnesses for ideal containment. Lemma 10.2 obtains its relation from a linear system with $D'>(1+br)^d$ and a grid of $h+1$ points per coordinate for relation degree $h$. The subsequent reduction uses a finite filtration and decreasing monomial replacements. The audit should carry the explicit representations through each replacement and stabilization, using $\Sigma^0_1$ induction on existence of a completed prefix. Invoking arbitrary ideal membership inside an induction would lose this justification. The final [label and matrix constructions][labels] must give a single threshold valid for every later prime. These checks determine whether the proposed short transfer succeeds.

[abc]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/abc4.tex#L204-L229
[box]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.26.0/flt.tex#L968-L1291
[direct]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.26.0/flt.tex#L614-L965
[height]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.26.0/height.tex#L225-L426
[reduce]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.26.0/flt.tex#L990-L1029
[small]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.26.0/flt.tex#L297-L440
[generator]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.26.0/flt.tex#L1115-L1291
[logic]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex#L195-L247
[price]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/abc4.tex#L2114-L2251
[adelic]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex#L8993-L9031
[laws]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex#L9583-L9609
[prime]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/abc4.tex#L2369-L2517
[gap]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/abc4.tex#L2900-L2969
[four]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/abc4.tex#L2734-L2747
[cert]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/abc4.tex#L4508-L4635
[grid]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/abc4.tex#L1832-L1938
[polar]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/abc4.tex#L1233-L1285
[aux]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/abc4.tex#L3482-L3843
[labels]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/abc4.tex#L3846-L4519
