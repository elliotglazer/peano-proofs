# From polynomial words to recurrence and directional projections

## Scope and conclusions

This note checks the deductions in §§84–85 and §90 and the projection argument in Appendix I of *Polynomial density Hales–Jewett in Peano arithmetic*. References to numbered results are to that manuscript. The finite recurrence theorem follows directly from Theorem 1.1. In particular its bound precedes the finite abelian group, all coefficients and the rank of a lattice used to present them. The lower mean for a stationary law also follows by finite counting. Appendix I addresses an additional computability question.

The review covers the order of the appeals at the end of §84, both laws for sampling configurations, the transfer of the symmetric result to physical arrays and the proofs of the analytic upper and lower bounds. It takes the earlier structural lemmas used in Theorem 84.1 and the rank calculation of Proposition 89.1 as inputs. It does not certify the entire density argument, the assignment of arithmetic ranks in §§88–89 or a formal derivation in PA.

Three qualifications affect the interpretation of the results.

* The bound on a positive time permits coincidences in finite groups. The box side length in the integer theorem can depend on the coefficients.
* Prescribing a minimum and a divisor for the side length permits a choice among admissible lengths. The explicit regressive Ramsey bound applies to a binary principal square. It does not supply the general dimension bound for arbitrary alphabets.
* The second jump is necessary for projection in a supplied process, even at one fixed word and input. The upper bound on relative squares concerns particular invariant kernels under the compact approximation condition in Definition I.5.

## 1. The return to finite words

The finite input is a product of uniform alphabets $D_j$ over all ordered tuples in $[n]^j$, $1\le j\le d$. Repetitions are allowed. A copy on successive nonempty blocks $B_1<\cdots<B_m$ has fixed letters at all tuples touching the complement of their union. On internal tuples each letter depends only on the ordered list of block indices. Theorem 1.1 supplies a copy admitting all such fillings at once for every family of density at least the prescribed rational $\delta>0$ once $n$ is sufficiently large. Both the minimum $K$ and the divisor $M$ for the block sizes are positive integer inputs.

The width induction in Theorem 84.1 uses a one-copy width $w=|G|$. A bound strictly below $w^2$ on a pair of copies would by itself be insufficient. Theorem 30.1 is used to produce a component of width strictly below $w$ on one copy. In the atom case, the ordinary instances of Lemmas 31.3 and 31.4 precede the coverage and positive mass assertions in §63. For a maximal nonzero subgroup $A$ passing the atom test, the replacement group $A\oplus(G/A)$ still has order $w$. The harmonic use of Lemma 31.3 requires the two separate supports and the approximations in §§64–66. It would be circular to appeal to the conclusion of Theorem 84.1 for the replacement group. At zero transversal tag the actual reduction in Theorem 83.2 is to width at most $|G/A|<w$, including the trivial quotient when $A=G$.

There are two distinct nullity assertions in the dispersed case. On a finite window the mean parallelogram product in a cyclic direction is the sum of fourth powers of moduli of its Fourier coefficients. This follows by expanding the four Fourier series and averaging the base point and the two increments. The vanishing absolute atom test thus gives the required directional fourth means. For a prime-order charge subgroup $B$, Theorem 29.1 and the ordinary case of Lemma 31.3 exclude every nonzero $M_B J_T(f\otimes\bar f)$ with $T\ne0$. For each reserve use this first with its own charge and $T=G$. The unmarked, all-moment hypothesis permits the generated projection test in §38. In Lemma 38.3 the character convention is multiplicative, so $c(u)\ne1$ implies $u\ne0$. For each such $u$ the conditioning field satisfies

$$
 D'\cap I_G\ \subseteq\ I_{\langle u\rangle}.
$$

The sum of squared norms of the projected cylinder masses is therefore bounded by the one in the absolute atom test, term by term. This supplies the reserve vanishing. Theorem 45.1 is the separate input that removes $J_T$ to obtain the free comparison nullity in §46. Taking real or imaginary parts preserves the fourth-mean vanishing by conjugation and the Fourier fourth-norm triangle inequality. The free comparison equation is still for the complex probe.

The coefficients in the sampling representation give a common positive bound. For $c=\sum_\nu|c_\nu|>0$, choose a single kernel for the whole chart with probabilities $|c_\nu|/c$. Jensen gives $|f[v]|^q\le\mathcal K(c^q|Y[v]|^q)$ for $q=2,4$. The conditional one-word law in the mixed chart is the assertion of the sampling lemma of §27 with the required common contacts. This does not require independence of the responses at different settings. These checks explain which earlier results are used in the two alternatives. After Proposition 1.6 the induction on missing letters is on the finite feasibility predicate $T(R)$ with all allowed auxiliary groups, followed by the return from rooted letters to ordered addresses in §1.

## 2. Which frequency is bounded?

For an address of length $j$, permuting positions preserves the property of being internal to a union $B$ of blocks. The block index map commutes with this permutation. Reading the first representative of each orbit from an independent ordered word gives independent uniform orbit letters. Restrict the logical templates to letters constant on the corresponding logical orbits. The output on every internal orbit is then independent of the physical representative used, and every exterior orbit is fixed. This justifies symmetry including diagonal pairs.

Fix a successful dimension $v$ at density $\delta/2$. Existence at a single dimension suffices for the ensuing counts. Given the sizes $(b_1,\ldots,b_m)$ of successive blocks, their union of size $h$ determines their division uniquely. With $o_j(n)$ the orbit count, put

$$
 e_n(h)=\prod_j |D_j|^{o_j(n)-o_j(h)}.
$$

For every size list with $K\le b_i$, $M\mid b_i$ and $h\le v$ there are $\binom vh e_v(h)$ descriptions on $v$ sites. Their sum is $Z_v$ of Corollary 84.2. A uniform $v$-set in $[n]$ and an independent exterior give a conditional density $X$ with $\mathbb E X\ge\delta$. If $p=\Pr(X\ge\delta/2)$, then $\delta\le p+(1-p)\delta/2$, so $p\ge\delta/(2-\delta)$. A good fiber contains at least one successful description. Sampling a description uniformly gives success probability at least $\delta/((2-\delta)Z_v)$.

For a fixed size list every $h$-set has exactly $\binom{n-h}{v-h}$ possible enclosing $v$-sets. The two stages of exterior sampling fill disjoint sets of addresses covering the entire exterior, including mixed tuples. Thus conditional on the list the union is uniform and the exterior has the required product law. A lower bound $\gamma$ on average success gives at least $\gamma\binom nh e_n(h)$ successful descriptions for some list. These count descriptions, which can coincide as sets of words.

In §85 the other law chooses a block tuple uniformly inside $[v]$. The weight of the size list is now proportional to $\binom vh$. For instance with one ordered binary square and no site bits, the relative weights for side lengths one and two change by the extra factor $e_v(1)/e_v(2)=8$ under the first law. Hence the two frequency conclusions require separate counts. At most $(m+1)^v$ block tuples are available. In a good fiber a successful tuple admits a completion of conditional mass at least $|D_1|^{-v}|D_2|^{-v^2}$. This gives (85.1), including the earlier four-filling specialization. For a single binary square, summing over all admissible subsets in a good fiber first gives at least $2^{-v^2}$, so

$$
 \sum_{K\le j\le v,\ M\mid j}\binom vj C_j\ge\delta\,2^{-v^2-1}.
$$

Here $C_j$ is the probability of both fillings for a uniform $j$-set and a uniform exterior. A uniform injection has uniform image on each prescribed subset. The estimate holds with loops in the symmetric model since it has only $v(v+1)/2$ independent bits.

For Corollary 84.3 first fix the description, then move its common exterior transformations to the beginning of the composition. Only distinct addresses are interchanged. The law of the point is preserved even if no inverse map is specified. Averaging over descriptions yields the claimed intersection of preimages. If a zero template acts by the identity, this intersection includes the requirement that the starting point belong to the event. With general maps the literal conclusion is the displayed intersection of preimages. For arbitrary group translations attached to sites and ordered pairs, the same averaging with the tuple law gives the earlier quadratic return estimate using (85.1).

## 3. Time, dimension and coefficients

Take $k,d>0$ and all ordered alphabets equal to $\{0,\ldots,k\}$. Choose $H$ successful for one block before introducing any group. For a finite abelian group $G$, a subset $A$ of density at least $\delta$ and arbitrary $g_{ij}\in G$ give letter $i$ weight $g_{ij}$ at each address of length $j$. With $g_{0j}=0$ and $S(w)$ the sum of the weights in $w$,

$$
 \mathbb E_{y\in G}\mathbb E_w 1_A(y+S(w))=|A|/|G|.
$$

Choose $y$ attaining at least this average. Let $x$ be $y$ plus the common exterior weight of a successful line. At length $j$ the active addresses are all of $B^j$, so their number is $h^j$ for $h=|B|$. The line supplies every $x+\sum_{j=1}^d h^j g_{i_j,j}$, including $x$ and all diagonal choices of the indices. This count uses the repetitions and the orientations. Counting subsets of size $j$ would change the polynomial basis. The cases $dk=0$ use time one. Corollary 84.3 also gives a positive fraction of successful origins at one such time using its own choice of dimension and size law.

This proves both the original assertion (P) for a homomorphism from $\mathbb Z^r$ and the coefficient-independent version. In one direction use $g_{ij}=\alpha(p_{ij})$. In the reverse direction take formal basis vectors $e_{ij}$ in rank $kd$ in (P) and then prescribe their images. This last reduction needs rank as a variable in one statement. Neither step assumes that the homomorphism is injective.

**The moment corner.** With $v(h)=(h,\ldots,h^d)$ the two increments in the square of $(\mathbb Z/q\mathbb Z)^d$ are $(v(h),0)$ and $(0,v(h))$. For $d\ge1$ and $q>H(d,2,\delta)$ the three points are distinct since $1\le h<q$. The formulation for all $q$ allows a degenerate corner. For $q=2$, $d=1$, a singleton has density $1/4$ and admits only even successful times. A requirement of three distinct points for every modulus would therefore be false.

**Integer boxes and cycles.** In $(\mathbb Z/2N\mathbb Z)^r$ the embedded set has density at least $\delta/2^r$. After fixing the corresponding $H$, take $N$ greater than every coordinate displacement in modulus through that time. The difference of two lifts has modulus at most $N-1$ per coordinate. Its difference from the prescribed displacement has modulus less than $2N$ and is divisible by $2N$, hence vanishes. No coefficient-independent side threshold follows. Even the scalar polynomial $Ct$ cannot give a positive-time pair in $[N]$ with $N\le C$.

For the cyclic reduction put $R=r!$ for $r>0$, choose $b=\lceil(2N-1)/R\rceil-1$ and $m_j=1+R(b+j)$. If $N\ge rR$, then $2N\le m_j\le3N$ for $1\le j\le r$. A common prime would be coprime to $R$ and divide a nonzero difference of indices of modulus smaller than $r$. The moduli are pairwise coprime and their product group is cyclic. Use group density $\delta/3^r$ and the same lifting argument. Conversely the box theorem applied once to the universal basis polynomials in rank $kd$ gives a fixed side $L$. A translate of the pullback of $A$ has density at least $\delta$ by averaging. The first-degree coordinate of a shift then satisfies $1\le h\le L-1$, independently of the actual coefficient images. The rank-zero case is immediate.

To enforce distinctness in the box, dilate past the roots of one nonzero component of each nonzero difference, including differences with zero. For integral coefficients the leading term dominates once the argument exceeds one plus the sum of the moduli of the coefficients. A common denominator dilation clears rational coefficients with zero constant term. For several variables of individual degree at most $b$, substitution of $t^{B^{j-1}}$ in position $j$, $B>\max(1,b)$, maps distinct monomials to distinct powers. This gives an existence assertion on a single curve. A lower density assertion in the full parameter box would need another argument.

**Lower mean.** For a measure preserving action $T$ of $\mathbb Z^r$, take $0\le f\le1$, $\int f\ge\delta$, $P_0=0$ and $P_i(t)=\sum_j t^jp_{ij}$ with integral vector coefficients. Put $a(t)=\int\prod_{i=0}^k T^{P_i(t)}f$. Write $W=(k+1)^{\sum_{j=1}^d H^j}$ with $H$ chosen for a word line at density $\delta/4$. For any dilation $s\ge1$ use weights $s^jp_{ij}$. Where the average of the $W$ shifted inputs exceeds $3\delta/4$, a proportion at least $\delta/4$ have value at least $\delta/2$, since the inputs lie in $[0,1]$. A line in this set supplies a product at least $(\delta/2)^{k+1}$. This proves the pointwise inequality of Proposition 85.5. Bounded telescoping extends it to cylinder completions. Integration removes the common exterior translation and yields

$$
 W\sum_{h=1}^H\binom Hh a(sh)\ \ge\ (\delta/4)(\delta/2)^{k+1}.
$$

Sum first over $s\le\lfloor N/H\rfloor$ using nonnegativity and $\binom Hh\le2^H$. Each time appears at most $H$ times. Dividing by $N$ gives

$$
 \liminf_N\frac1N\sum_{t=1}^N a(t)
 \ge\frac{(\delta/4)(\delta/2)^{k+1}}{2^H W H^2}.
$$

For $dk=0$ take $H=1$ and the unique word. Repeated displacement values still occur as repeated factors in the product. Restricting to multiples of a common denominator $b$ costs a factor $1/b$ in the lower mean. This also proves the positive lower mean on any invariant subfactor by applying it to a bounded input of that factor.

The earlier polynomial coloring consequence follows by choosing a largest color class in a translated box of side $2B+1$. Take $B$ at least the time bound for group density $1/(q2^r)$ and greater than the maximum displacement through that bound for $q$ colors. The preceding lift gives a monochromatic configuration at time at most $B$. The earlier separate characteristic-factor estimates for polynomial averages with varying coefficients are not needed for these deductions.

## 4. The physical size in §90

For Theorem 86.1 put $p=\lceil1/\delta\rceil$, $h=M\lceil K_0/M\rceil$ and $B=2^{40}$. Let $N_0=V(\delta,M,K_0)=R_{514}(2^{64B}+2p+h+20B+100)$ with the regressive Ramsey convention of that theorem. The input $P(2p,n)$ asserts the two-filling conclusion for a symmetric $n$-site matrix with loops at density $1/(2p)$, with some nonempty changed set. The argument uses more than the final witness bound of the reflection theorem. Its proof with input bound $2p+h$ gives $p,h<a_1$, a witness $1\le n<a_2$ for $P(2p,n)$ and $a_{i+1}>2^{2a_i}$ through $a_4\le N_0$. In particular $L=hn<a_2^2$. For these large $a_2$,

$$
 \log_2\!\left(L(4p^2 2^{L^2}+1)\right)
 \le L^2+\log_2 L+\log_2(4p^2+1)
 < a_2^4+4\log_2 a_2+3
 < 2a_2^4 .
$$

As $a_3>a_2^4$, the required number of sites is less than $a_4$. A bare bound $n\le N_0$ would not supply this room. For $M=K_0=1$ the additive contribution $h+100$ in the Ramsey argument is $101$, as in the introduction.

Take $\ell=\lfloor N/L\rfloor$ disjoint lists. For a fixed logical symmetric matrix $y$ the indicator of its full prescription on list $i$, normalized by its probability, is $r_i$. Its second moment is $2^{L^2}$ in the ordered model and $2^{L(L+1)/2}$ in the symmetric model. Independence across lists gives

$$
 \left|\mathbb E f\left(\ell^{-1}\sum_i r_i-1\right)\right|
 \le \sqrt{2^{L^2}/\ell}<1/(2p).
$$

Average this estimate over uniform $y$. For each list the exterior law is independent of $y$. A single list and a single exterior therefore give logical density at least $1/p-1/(2p)=1/(2p)$. Treating the physical prescription as a uniform physical matrix would be invalid. In particular the two off-diagonal orientations are forced equal in this prescription. The second moment calculation pays for that change of law. A logical changed set of cardinality $j$ lifts to a physical side of length $hj$, which can be larger than $h$.

For Corollary 90.1 set $\delta_1=\delta$, $v_i=V(\delta_i/2,M,K_0)$ and $\delta_{i+1}=\delta_i2^{-v_i^2-v_i-1}$. The two losses in a reserved square are at most the factors $2^{v_i^2}$ for its bits and $2^{v_i}$ for the choice of a subset, following the good-fiber factor $1/2$. Fix all incident bits outside the selected square by averaging before recursing on the unused sites. This keeps the mixed rectangles fixed through all $2^\ell$ completions. Existence of a variable-length list of thresholds uses number induction with fixed Ramsey arity. In Corollary 90.2 put $m=V(\delta/2,M,\max(2,K_0))$. Take one letter in $D$ per site, one in $E$ per unordered pair of distinct sites and one in $F$ per ordered pair of distinct sites. One logical filling fixes one physical assignment of mass

$$
 Q^{-1}=|D|^{-m}|E|^{-\binom m2}|F|^{-m(m-1)} .
$$

This remains true if the map from logical fillings has collisions. For $s=1+\lceil4Q/\delta^2\rceil$ lists the loss is at most $\sqrt{Q/s}<\delta/2$. At least two changed sites ensure that two different triples which differ only in a pair component still yield distinct assignments. Arbitrary independent choices on all mixed rectangles belong to the qualitative theorem, beyond the successive-square conclusion of §90.

## 5. Directional projections on a supplied process

The following checks use the countable cylinder presentation and bounded real inputs of Appendix I. For an oracle $\xi$ computing the cylinder probabilities write $J_1=\xi'$ and $J_2=\xi''$. All operator computations on later inputs have access to their names and the stated bounds.

### Finite averages and the first jump

Let $X$ be a stationary binary shift on $\Lambda=\mathbb Z^r$. For a word $V=(v_1,\ldots,v_l)$ of nonzero directions, the cube $C_V$ is specified by the joint means of

$$
 \int_X \prod_{\omega\in\{0,1\}^l}T^{\sum_i\omega_i h_i v_i}f_\omega
$$

as the shortest side of an integer box in the $h_i$ tends to infinity. With all entries equal to a real $f$ and $l>0$ the mean is $U_X^V(f)^{2^l}$. The conditional mean of the off-root product given the root is the dual function $D_V$, and $Z_V(X)$ is the factor it generates as the entries vary. Write $E_A$ for orthogonal projection to a factor $A$. The empty word gives the original space and constant duals.

Lemmas I.15–I.17 give a list of possible thresholds before a finite system is supplied. In the inversion step the identity input is absorbed in $b_0=A_B(u)f_0/\|u\|_\infty$. Translating the pairing by $T_j(h)$ and averaging in $h$ gives exactly $\|A_B(u)\|_2^2/\|u\|_\infty$. For a test shift of norm at most $s$ the two boundary strips per direction cost at most $2ms/\ell(B)\le\gamma/2$, and mesh rounding costs at most $\gamma/4$. One mixture therefore works at all the required shifts.

In the decomposition, the structured polytope contains the sup ball of radius $\gamma$. With positive atom weights the polar constraint is bounded. Separation using the rational closest point gives $J$ normalized separators if every decomposition fails. The cross bound follows because $i<k$ gives $p_{s_k}(\phi_i)\le1/C_i\le\eta(C_k)/4$, so $2\phi_i\in P_k$. Their sum has squared norm simultaneously at least $J^2$ and at most $4J/\delta^2+J(J-1)/2\le J^2-J/2$ in the local notation. After the exceptional set truncation the polar error increases by at most $3\delta^2/C_i$, and $|u|\le3C_i$. Inversion gives the uniform term at most $\varepsilon/6$ on each box. Applying the induction hypothesis on the disjoint union weighted by the mixture is important. Separate applications on different components might yield incompatible thresholds. The total cost is at most $\varepsilon/4+\varepsilon/3+8\varepsilon^2/1000<\varepsilon$.

For a failed uniform Cauchy condition choose two strictly offending boxes at every proposed scale and let $F$ bound their coordinates. Use this same function throughout the finite criterion. The resulting finite list of squared distances consists of rational linear combinations of finitely many cylinder masses. A single torus model approximates the entire list. Indeed a rational marginal on $[L]^r$ within $\kappa$ in $\ell^1$, with independent uniform origin modulo $L$, has error at most $\kappa+2rR/L$ on any cylinder supported in $[-R,R]^r$. Choose this error small compared with all the strict gaps after allowing the coefficient sums. This contradicts the finite criterion. The argument applies to the arbitrary linear maps of all averaging variables used later, including repetitions and the identity.

A strict violation of a proposed Cauchy stage is enumerable relative to $\xi$. A single jump therefore supplies all absolute cube integrals and bounded cylinder duals at once, regardless of the word length. The uniformity in interval starts also justifies taking inner limits while retaining sufficiently long outer intervals.

### Projection, restriction and the join

The zero face has the cube law of the subword. To append $w$, keep the final interval fixed and take the earlier box limits first. The remaining mean is the pairing on $C_V$ against the invariant projection for diagonal $T^w$. Thus the new cube is the relative square over these invariants. The mean ergodic step follows by telescoping differences and using contraction on their closed span. Positivity follows by using identical tensors on the two halves. On an absolute cube the differences of bounded cylinder tensors give a $J_1$ list for the complement of the diagonal invariants. Its projection costs one further jump and restricts to each intrinsic cube by the same averaging identity.

For Lemma I.3 assign fresh increments to each occurrence of each dual. At position $i$ translate the point by $tv_i$ and subtract $t$ from every increment in slot $i$. The entries containing the slot are unchanged and are discarded by Cauchy–Schwarz. The remaining copies share the other increments. After all positions the two copies of each step give a difference of independent uniform increments. Conditional on the first, the difference is uniform on a translated interval. Uniform convergence in the starts gives the product bound by $U_X^V(f)$. The proof only needs a finite number of products at a time, with the bound independent of that number.

For Proposition I.4 write $P=E_{Z_V(X)}$, $S=Z_V(A)$ and take $g\in A$, $|g|\le B$. Intrinsic duals equal ambient duals by their unintegrated averages. For a near minimizer $p\in S$ with excess squared distance at most $\epsilon^2$ and $|p|\le B+1$, variation of $r=g-p$ gives $|\langle r,z\rangle|\le\epsilon\|z\|_2$ on $S$. Taking the dual with all entries $r$ bounds $U_X^V(r)^{2^{|V|}}$ by $\epsilon(2B+1)^{2^{|V|}-1}$ for $V\ne\varnothing$. Fix a dual polynomial approximating $Pg$ before decreasing $\epsilon$. Lemma I.3 controls its pairing with $r$ and the approximation error costs at most $2B+1$ times its norm. Thus

$$
 \|Pg-p\|_2^2=\langle r,Pg\rangle-\langle r,p\rangle\longrightarrow0 .
$$

Hence $P$ preserves $A$ and by self-adjointness preserves its orthogonal complement. This is the reason the projections commute. The empty word gives constants directly.

Now let $A$ be a finite intersection of such factors, allowing $X$ itself. For a splitting $\Lambda=D\oplus\Delta$ and a word $V$ put $Y=Z_V(A)$, $Z=\bigvee_U Z_{V,U}(A)$ and $\mathcal B=\bigvee_U Z_{V,U}(X)$, with $U$ ranging over words of directions in $\Delta$, including the empty word. Definition I.5 requires that, at any given tolerance, every translate $T^sb$ of a fixed bounded $b\in A$, $s\in D$, be approximable by $\sum_i a_i c_{i,s}$ with a single finite list of bounded $a_i\in A$. Each $c_{i,s}$ belongs to $Y$ and is zero or a product of at most a fixed number of normalized duals of subwords of $V$. This is $K(A,D,V)$.

Projection onto an ambient algebra listed in $J_1$ costs $J_2$ by the strict upper test for the infimum of squared distances in Lemma I.11. For the ambient join $\mathcal B$ take the algebra generated by all allowed words directly. The nested prefixes of Lemma I.8 exhaust it. Applying $E_A$ to approximants from this union proves $Z=A\cap\mathcal B$ and $E_Z=E_A E_{\mathcal B}$. This avoids taking another infimum on lists already given in $J_2$. On general cylinders both projections are needed for the relative law. On an input in $A$, $E_{\mathcal B}$ alone suffices.

For Proposition I.7 consider a generator in $A'=Z_{W,w}(A)$, where $W$ extends $V$. On $C_W(A)$ it is the root projection of $b(z)L(x,z)$ with $x$ the root, $z$ the remaining variables and $L$ invariant for diagonal $T^w$. In its translate by $nw$ only $b$ has to be translated. Replacing $L$ once by a tensor sum $\sum_i a_i(x)b_i(z)$ costs at most $\|b\|_\infty$ times the approximation error simultaneously for all $n$. The resulting coefficients are $W$-duals in $Z_W(A)$, unchanged by ambient interpretation. Projecting the $a_i$ to $A'$ preserves the approximation. The closure step for products uses clipping on the bounded range of each finite sum before multiplying. For a sum of subgroups first translate an approximation and then approximate its fixed list under the second subgroup. For a finite-index enlargement combine lists for the finitely many cosets. These operations keep the number of dual factors bounded before the translate is chosen.

### The relative-square calculation

On the relative square $A\times_Z A$, the integral of $a\otimes b$ is $\int E_Za\,E_Zb$. Write $L_b$ for the invariant projection of $b\otimes b$ under diagonal $D$. On tensors the conditional maps onto the first coordinate and the common base give $aE_Zb$ and $E_Za\,E_Zb$ respectively. Bounded approximation and contraction thus compute both maps from the absolute projections.

Only the distinguished kernels $L_b$ under $K(A,D,V)$ require the following argument. Projection by a new Cauchy test on the relative-square presentation could require an additional jump. Instead form the space of translate expressions of Proposition I.13. Expand each dual occurrence with its own averaging block, retaining the translate parameter $s$ as a further variable. All exponents in the expansion are linear in the joint variables. The joint criterion computes the mean pairing in $J_1$. Restore exact duals from inside out. At each step take the relevant limit with the remaining boxes fixed, preserving the same weak error bound whenever the remaining lengths exceed the original threshold. This uses numerical induction over a coded expression. No tower of limit decisions is needed.

Let $\Pi$ project onto the closed span of the indicated dual algebra in the mean space, and put $h_s=bT^s b$. The squared norm $M_b=\|\Pi h\|^2$ is available in $J_2$. For actual algebra approximants $p_j$ to $\Pi h$, clipping and polynomial approximation give a uniform bound in $j,s$. This follows because clipping decreases squared distance to $h$ and excess squared distance in the subspace equals distance squared to $\Pi h$. Only the expressions $p_{j,s}$ are used pointwise. An abstract element of the completed mean space need have no pointwise representative. Write $r_{j,s}=h_s-p_{j,s}$. Orthogonality against the all-residual dual yields for every fixed allowed nonempty word $W$

$$
 \mathbb M_s U_X^W(r_{j,s})^{2^{|W|}}\longrightarrow0.
$$

Indeed that dual is in the projected subspace by bounded approximation, with norm bounded independently of $j$. The pairing with $r_j$ therefore equals its pairing with $\Pi h-p_j$.

For a fixed tolerance $\rho$ use Definition I.5 on $b$. Multiply by $b$, project and approximate the finitely many fixed $E_{\mathcal B}(ba_i)$ by products of bounded cylinder duals, to total error below $\rho$. The variable coefficients are bounded products of duals of subwords of $V$ and already belong to the base. Choose one prefix $W$ containing all words used. Lemma I.3 gives

$$
 |\langle r_{j,s},E_Zh_s\rangle|
 \le C\rho + C_\rho U_X^W(r_{j,s}),
$$

where $C_\rho$ is independent of $j,s$. The left pairing equals $\|E_Zh_s\|_2^2-\langle p_{j,s},h_s\rangle$ because $p_{j,s}\in\mathcal B$ and $h_s\in A$. Take box means, then let $j$ grow for fixed $\rho,W$, then decrease $\rho$. This proves the identity $\mathbb M_s\|E_Zh_s\|_2^2=M_b$ uniformly in the starts. The order matters since neither $W$ nor $C_\rho$ need be uniform in $\rho$. For $D=0$ no averaging is needed, and for $V=\varnothing$, $\Delta=0$ the base consists of constants and the ordinary product law suffices.

For $v=b\otimes b$ the same mean is the mean of $\langle v,U^sv\rangle$. Uniformity in the starts gives $\langle v_F,v_G\rangle\to M_b$ as $G$ grows, uniformly in $F$, for box averages of the diagonal translates. The limit is the invariant projection and $\|v_F-L_b\|^2=\|v_F\|^2-M_b$. Search in parallel for strict success $\|v_F\|^2<M_b+\epsilon^2$ using $J_2$. This search needs neither a test deciding $K(A,D,V)$ nor a computable modulus in that condition.

The conditional approximation of Proposition I.10 has the correct shifted error. In the notation of Lemma I.9, $R=1-\mathcal L/B$ satisfies $\|Ru\|^2\le\|u\|^2-q(u)/B$ and $q(Ru)\le q(u)$. Sum from $N$ to $2N$ and pair $f$ against $R^{2N}f$ to obtain the stated error $\eta+\sqrt{JB/(N+1)}$. For the invariant kernel $K$ and tensor approximation $L$,

$$
 T^sf-G_s=T^s(f-K*\phi)+(K-L)*(T^s\phi).
$$

Only the first error is translated. Conditional Jensen and $E_Z E_x=E_Z^{\rm rel}$ give the second error at the original base. Translating the tensor approximation as though it were invariant would not justify this estimate.

### The lower bound and the choice of a law

The two conclusions about oracles have different quantifiers. On a computable consistent system of closed linear constraints, failure of indefinite extension of a prefix with finitely many halting computations forbidden has a witness at one finite length. Using $0'$ to decide this test at successive indices gives a path $\xi$ and its jump uniformly in $0'$. Thus $\xi''\le_T0''$. The selected law need not itself be computable.

For the sharpness example of Proposition I.14, a genuine halting trace with oracle $0'$ eventually defeats every smaller spurious trace. In the absence of a genuine trace every fixed code is eventually excluded. A change at time $t$ alters a window of diameter $R$ in total variation by at most $R/L_t$, which has an effective summable tail. At such a change four positions $0,a,b,a+b$ sampled as in the proof are in distinct blocks outside the three exceptional conditions $a<L_t$, $b<L_t$, $|a-b|<L_t$. They lie within half a period, so the estimate works at every offset. The fourfold correlation in the final law at this scale has modulus at most

$$
 4L_t/H_t+4H_t\sum_{n>t}L_n^{-1}
 \le 2^{1-t}+2^{-t-5}.
$$

The second term uses $P_t/L_{t+1}=2^{-t-6}$. Infinitely many changes force the fourth seminorm power to vanish by joint convergence. Finitely many changes give a periodic law.

The marker pair at consecutive positions, repeated at distance $q_e=e+6$ with no intervening start, picks exactly component $e$ at phase zero. Its probability is $c_e=2^{-e-1}/q_e$. For the marked sign $g_e$ in the nonhalting case both increments must be multiples of $q_e$, accounting for the factor $2^{-e-1}/q_e^3$ in the cube integral. In the periodic case, for the residual $u=g_e-Pg_e$ of period $p$, retaining multiples of $p$ gives $0=U^{(1,1)}(u)^4\ge p^{-1}\|u\|_2^4$. Thus $Pg_e$ is zero or $g_e$ respectively. Self-adjointness distinguishes the two cases by pairing $2T^3 P f_0-1$ with $g_e$. The values are $0,c_e$. Input error $c_e/16$ and arithmetic pairing error $c_e/8$ leave total error at most $c_e/4$, so comparison with $c_e/2$ recovers the second jump from any fast name.

This lower bound concerns projection of a specific coordinate in one computable shift. Neither a uniform rate for finding a finite recurrence witness nor a lower bound on induction for the finite theorem follows from it.
