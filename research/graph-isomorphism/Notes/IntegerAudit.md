# Integral reduction and the two terminal lifting problems

## Scope and finding

The claim checked is Lemma `pr:integer` and its use to compute finite abelian coordinates, simultaneous corrections and generators of **whole** kernels. I obtain the asserted polynomial bit bounds and the required lifts under the stated hypotheses. No manuscript change is needed. Below I give finite certificates for two steps that could otherwise require quantification over an infinite lattice, and spell out the lifts on both sides of the terminal calculation.

The principal texts checked have the following SHA-256 digests of UTF-8 text with LF line endings.

| Text | Lines used | Digest |
|---|---|---|
| [Arithmetic conventions](../graph.tex) | 86–165 | `583bf1e66dc6c146327f86c89b22aa12d9fc17bf698b1eb1dd06453cd0cffd81` |
| [Primitives](../Sections/Primitives.tex) | 17–145, 498–517 | `f299e686643665b22c3d84d3d41104aa72fb3b05dfb9a816369614320e1ffb59` |
| [G3](../Sections/G3.tex) | 174–206, 397–607 | `7cac0fa65e3a332bbbcfa12b4a8f5b810fab8657db6d2f53ead2ed4f9061b392` |
| [G5](../Sections/G5.tex) | 11–89, 301–365, 411–438 | `28fdbe010ae8d5682525eab04a382275f28cfaf765be7784cefd9a5446fd7c63` |

I compared [Review4 §1](Review4.md#1-integral-normal-forms), [Review3](Review3.md), [Review5](Review5.md) and the two right-action calculations in [AffineAudit](AffineAudit.md). The links below to the original construction use the revision fixed by `graph.tex`. I use the constructive membership and normalized-product algorithms of G5 and the affine transporter on elementary layers in `Primitives.tex`. This check concerns their exact inputs and the return to permutations, without a second proof of the general affine transporter.

## 1. What the integer primitives must return

The [integer coding](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Cited/AlgoLinear.lean#L35-L61) uses a sign and binary digits. At [positions 15 and 16](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/LinPrims.lean#L11-L42) the [two specifications](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Cited/AlgoTerminal.lean#L104-L174) require a left unimodular multiplier for a full-column-rank $r$ by $c$ matrix, $1\le c\le r$, and **both** multipliers for Smith form of a nonsingular square matrix of positive order. Hermite form uses positive upper triangular pivots, column entries above each pivot in its least nonnegative residue range and zero rows below the leading square. Smith form uses positive pivots in divisibility order. The required entry bound is $2^{s^d}$ strictly, for a fixed $d$ and $s$ input cells. The distinct unrestricted Smith task in `AlgoLinear` does not enter this calculation.

### Two-sided certificates for row reduction

Injectivity on integer columns gives rational rank $c$ by denominator clearing. Take a nonsingular $c$-row minor by first available pivots and append the $r-c$ unit columns on the complementary rows. For the square matrix $B$ so obtained put $\Delta=|\det B|>0$. If input absolute values are below $2^a$, with $1\le a\le s$, put $D=r(a+r)+2$. We have $r\le s$, $s\ge2$, $D\le3s^2$. Every initial minor is bounded by $r!2^{ar}<2^D$. After each pivot block the entries of the remaining block are bordered minors divided by the pivot minor, by eliminating the border in the determinant. Use reduced fractions throughout. One update before reduction takes a fixed number of products and additions of such fractions. For inverses one can compute each cofactor by this same procedure, including the empty minor $1$. The minor *bound* involves a factorial, but computing the minors takes polynomially many operations.

At column $i$ keep a matrix $M$ of the earlier basis rows followed by the active rows, whose first $i-1$ entries vanish. Include separate active rows $\Delta e_j$ for $j\ge i$. The useful invariant consists of **two finite integer matrices**
$$
                   M=F B,\qquad B=R M.
$$
Initially append the special rows by the signed adjugate and take the reverse projection. The ordinary active tails can be reduced modulo $\Delta$ with these special rows. Record their subtractions in one direction and additions in the other. Keep the special rows themselves unreduced.

Save the active list. Start the gcd row at $\Delta e_i$ and skip zero entries. Given the row so far and the next old row, take their Bézout combination at column $i$, reducing every later entry modulo $\Delta$ via the later special rows. This gives a row $v$ with positive $i$-th entry $g$, and a recorded expression in the old rows. The next list contains $v$ as the new basis row. For every old active $z$, **including** $\Delta e_i$, take
$$
                   z-(z_i/g)v
$$
and reduce its later entries by the special rows, retaining the later special rows separately. Update the earlier basis rows by division in column $i$ and then reduce their tails the same way. One may omit zero rows while recording their positions. This works for $\Delta=1$ even when every ordinary active row reduces to zero.

These operations exhibit $M'=E M$. They also give $M=J M'$ without reversing a gcd computation. For each old row add back the recorded multiple of $v$ and the recorded later special rows. Those rows are present in $M'$ or are explicitly zero. Set $F'=EF$, $R'=RJ$. Thus the induction only checks finite equalities. To deduce the kernel description at any stage, the earlier basis rows have independent leading coordinates by positive triangularity. Hence an expression with zero leading coordinates has their coefficients zero. At termination the nonzero rows are the square reduced $H$. Now $H=FB$, $B=RH$ give $RF=I$, so the multiplier $U=HB^{-1}$ is integral unimodular. Delete the appended columns from $UB$ and **keep all $r$ rows of $U$**. These last rows will supply homogeneous solutions.

For size control the active list grows by at most $r$ rows per column. A gcd takes at most $2D+2$ divisions by the two-remainder halving bound. Products of the two-by-two Euclidean step matrices bound the coefficients by $2^{8D^2}$ in absolute value. Since ordinary tails are reduced after each gcd, a row before its next reduction still has $O(D^2)$ bits per entry. The forward and reverse certificates are optional for execution. For induction one can record elementary row appends, deletions with the above recovery instructions, and additions one at a time. There are polynomially many, on lists of length $O(r^2)$ and with polynomial-bit coefficients. Matrix products for these instructions add at most the sum of the coefficient bit lengths and one logarithm of the intervening dimension per factor. This bounds the certificates uniformly. The actual multiplier and its inverse have the sharper expressions $HB^{-1}$ and $BH^{-1}$. The cofactor estimate $r!2^{rD}<2^{2D^2}$ bounds either multiplier by $2^{4D^2}$ entrywise, also when the input is a transpose of an earlier reduced form of determinant magnitude $\Delta$.

### A determinant certificate for the transpose test

Write $H'=P H^t$ for a new row reduction. Let $A_i,B_i,C_i$ denote the leading $i$ by $i$ blocks of $H^t,H',P^{-1}$ respectively. Since rows below the first $i$ of $H'$ vanish in the first $i$ columns,
$$
                     A_i=C_i B_i .
$$
The prefix product of $H'$ therefore divides that of $H$ in every position. At a strict change adopt $H'$ and decrease the product of the prefix products by at least a factor two. It starts at most $\Delta^r$, giving at most $rD$ strict steps.

If all products agree, every $C_i$ is unimodular. For $j>1$ set
$$
            u_j=(P^{-1})_{j,1:j-1}\, C_{j-1}^{-1}.
$$
Then $(H^t)_{j,1:j-1}=u_j A_{j-1}$. Thus the lower unitriangular matrix $Q$ whose $j$-th row begins with $-u_j$ satisfies $QH^t=\operatorname{diag}(H)$. Each subtracted row is an **original** earlier row. This gives a single simultaneous clearing $H Q^t$ at the last comparison, with no need to adopt $H'$. Equivalently it can be executed in descending $j$. The same coefficients are obtained by solving with $A_{j-1}$, so their bit sizes obey the preceding minor bound. This argument uses only integer identities on finite arrays and also applies in size one.

For $H=L A^{(\epsilon)}R$ with original input $A$ and $\epsilon$ indicating transpose, the strict update takes $(L,R)$ to $(P R^t,L^t)$ and flips $\epsilon$. After clearing, transpose back if needed, interchanging and transposing the multipliers. In the final two-pivot operation of `Primitives.tex` 100–111, $ua+vb=g$ makes both determinants one. The off-diagonal entries vanish by cancellation and the outputs are $g,ab/g$. Each earlier finished pivot divides both. During a pass the current pivot decreases by divisibility, so keeps dividing all previously passed entries in that pass. The positive diagonal product stays $\Delta$.

Counting the initial reduction, at most $rD$ updates, one clearing and at most $r(r-1)/2$ pairs gives at most $2+rD+r(r-1)/2$ factors per side even after interchanges. Each is bounded entrywise by $2^{10D^2}$ using the same gcd estimate and the bound on $Q$. Since maximum entry norms satisfy $\|XY\|\le r\|X\|\|Y\|$, the accumulated entries still have fewer than $100D^4\le8100s^8<s^{24}$ bits, as in [Review4](Review4.md). All Euclidean, pivot, transpose and pair loops therefore have polynomial bit cost by binary school arithmetic. In the induction convention of `graph.tex` 108–125 the certificate equalities, determinant bounds, signed divisions and loop prefixes are bounded tests. In particular no induction hypothesis asserts equality of two unbounded sets of integer combinations.

## 2. Section coordinates and complete equation solvers

Suppose $N\unlhd A$ in degree $f$ with $A/N$ abelian and list generators $a_1,\ldots,a_t$ modulo $N$. For each $i$ the group $P_i=\langle N,a_1,\ldots,a_{i-1}\rangle$ is normal in $A$. Start with $f!$ and divide by each prime up to $f$ as long as division is exact and $a_i$ raised to the trial exponent belongs to $P_i$. Powering uses binary squaring. A failed division cannot become valid under later divisions, since raising a successful power to an integer multiple preserves membership. Thus the terminal exponent $d_i$ is exactly the order of $a_i P_i$ by divisibility, with at most $f$ failed tests and $\operatorname{bits}(f!)$ successful ones per generator. This uses trial division only in the permutation degree.

Use [constructive membership](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Cited/AlgoTerminal.lean#L178-L243) as proved in G5 39–78 on $a_i^{d_i}\in P_i$. Replace each preceding generator by its unit vector and the generators of $N$ by zero. Replace inversion by negation and multiplication by addition. The empty identity expression gives zero. In a program of length $l$ every coordinate magnitude is at most $2^l$ by induction, even for repeated use of earlier instructions. With output counts $c_j$, the relation is
$$
                    d_i e_i-\sum_{j<i}c_j e_j .
$$
At each descending pivot, signed division leaves an exponent from $0$ to $d_i-1$. Two distinct reduced vectors cannot agree in the section, by projecting at their last differing coordinate modulo $P_i$. These relations therefore present the section, including redundant generators with pivot one. If $C$ bounds the relation entries, one division of a vector of maximum norm $X$ leaves norm at most $(1+C)(X+1)$. Over $t$ steps this adds only $O(t\operatorname{bits}(C+2))$ bits. To evaluate a class use a fixed ordered product of the signed powers of the actual $a_i$. The converse uses the same count rule for a program on the generators and $N$. Neither direction assumes a homomorphic splitting.

Write $T$ for target relation rows, including any subgroup images killed by a quotient. For simultaneous equations stack image rows $B$ above $T$ in a matrix $M$, using disjoint blocks for direct sums. The original triangular relations give full column rank. For $c>0$ target columns calculate
$$
                U M=\binom{H}{0}.
$$
Solve $zH=w$ from the leftmost column by exact signed divisions. On success $(z,0)U$ is a solution on the original rows, of which only the coefficients on $B$ are required. On failure no solution exists, by applying $U^{-1}$ to coefficients. Every solved prefix is a solution on a nonsingular leading block, so its size is bounded by Cramer's rule with the right side included. The [kernel calculation](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/LinHermite.lean#L53-L125) is exact because $vM=0$ forces the first $c$ coordinates of $vU^{-1}$ to vanish. Projecting the remaining rows of $U$ to the $B$ coordinates gives all homogeneous exponent vectors modulo target relations. For example $M=(2,4)^t$ admits $U$ with rows $(1,0),(-2,1)$, giving kernel $2\mathbb Z$ for the image of $2$ modulo $4$.

If $c=0$ the empty target is automatic. Keep all free source unit vectors for the homogeneous problem. With zero source generators and positive target dimension the test is simply relation membership. Unit pivots can be retained. For cyclic coordinates use Smith form $L H V=\operatorname{diag}(m_i)$ on the positive square block. The row map is $w\mapsto wV\bmod(m_i)$ and its inverse uses $V^{-1}$, by [the Smith convention](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/LinSmith.lean#L48-L68). Solving with $V$ is full rank, with [the empty case bypassed](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/LinUnimodularSolve.lean#L8-L60). Thus no rectangular Smith call or singular inversion is hidden here.

For the characteristic filtration of `Primitives.tex` 503–517 retain these cyclic coordinates. Let $a$ be the current product of primes already used and $p$ the next prime. In a component of order $m$ put $g=\gcd(a,m)$. The layer $aC_m/paC_m$ contributes a coordinate precisely for $p\mid m/g$. Its generator is $a$ modulo $m$, and the coordinate of $u\in aC_m$ is
$$
                  (u/g)(a/g)^{-1}\pmod p .
$$
Indeed $g\mid u$, $a/g$ is invertible modulo $m/g$, and a change by $m$ in $u$ does not alter this answer. Lift that coordinate by multiplying by $a$. Use differences from the fibre origin, evaluating each acting generator at the origin and these basis translates to read its affine matrix. This includes zero layers. Computing with the original moduli at every step avoids iterating a polynomial growth estimate on changing presentations.

## 3. One common permutation for all pieces

Use G3 438–502 and G5 301–355. The kernel $Z$ fixes every object, $[A,A]\le Z\le A$, and $A$ is normal in the acting group. In particular every piece stabilizer $B_T$ in $A$ is normal in $A$ and contains $Z$. Each intersection obtained so far is normalized by the next $B_T$. For local tests $Gx\cap H$ with $H$ normalizing $G$, write $x^{-1}=u g$ with $u\in H,g\in G$ by the paired-group construction in G5 80–85. Then $u^{-1}=gx$ and the whole answer is $(G\cap H)u^{-1}$. The two-colour restriction of G5 333–348 uses $AH_x$ with $A\cap H_x$ normal there and fixing $x^A$ since it contains $Z$. The distinguished colour restricts the answer to $H_x$. Thus the required local representatives and stabilizers are available by normalized intersections.

Take $t$ generators of $A$ modulo $Z$ and their triangular relations. For $p$ pieces stack those relations separately in each of the $p$ blocks, append the exponent rows for $B_T/Z$ in each block and append $t$ diagonal rows $(e_j,\ldots,e_j)$. Padding local lists to $l$ rows gives [the precise matrix](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/LinObjectNormalMath.lean#L13-L68) with $(t+l)p+t$ rows and $tp$ columns. The relation blocks prove full column rank when $tp>0$.

For actual offsets $w_T$ in the product, solve with right side $-(w_T)_T$. Retain the coefficients on the diagonal rows. Their fixed-order power product gives $a\in A$ with
$$
                         w_T+a\in B_T/Z\quad\text{for all }T
$$
in $A/Z$, the [common correction condition](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/LinObjectCommonLiftMath.lean#L13-L54). This requires offsets **before** taking the diagonal quotient. Given the affine solution, recompute them by the local tests on the moved configuration. The assertion that the class vanishes guarantees solvability, but its zero coordinate alone would supply no correction. For example, a diagonal nonzero displacement in two copies of $C_3$ needs its common negative even though its quotient coordinate is zero.

More precisely let $B\tau$ be the profile transporter and $Dh$ the remaining right-action transporter to zero in $\tau^{-1}B\tau$. The [left-action test](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/LinObjectAffineCorrection.lean#L26-L54) from zero to $w$ is equivalent since $w^g=0$ if and only if $0^{g^{-1}}=w$. Here $A\le D$ because its action adds a diagonal displacement and is trivial by conjugation on $A/Z$. For $d_0=1$ and generators $d_i$ of $D$, recompute the offsets after $\tau d_i h$ and let $g_i=\tau d_i h a_i$ be the corrected maps. As in [AffineAudit](AffineAudit.md), the target stabilizer in this calculation is
$$
                     \left\langle\bigcap_T B_T,\ g_0^{-1}g_i\right\rangle .
$$
Modulo $A$ this gives $h^{-1}Dh/A$. Its kernel is the intersection displayed because different pieces belong to distinct $A$-orbits. Conjugate on the left by $g_0$ and on the right by $g_0^{-1}$ for the source stabilizer. Two empty lists give the full acting group and just one empty list gives failure. When $A/Z$ is trivial its elements fix the objects, so no correction is necessary.

## 4. Row lifts and the whole source kernel

For G3 174–206 and 504–587 use $K\le H^q$, $U_*\unlhd H$, $[U,U]\le U_*\le U\unlhd H$ and $\varphi:U\to V=U/U_*$. The sum law characterizes $M_0=K\cap U^q$. A prescribed $h\in H$ has a lift $k(h)\in K$ by constructive membership on the reference-row projection followed by evaluation on its original generators. Its coordinates $k_i(h)$ belong to $hU$. Any two such lifts differ by $M_0$.

After restoring any type alignment, let $h$ be successful on the affine labels. Choose an even matching $\sigma$ on corresponding types. With no repetition the sign coordinate enforces it. With repetition a transposition of two equal-type matches can adjust it. For an entry $gJ$ of the $H$-table, [factor](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/TermJAlg.lean#L120-L154) $g^{-1}h=j u$ with $j\in J,u\in U$. This uses $U\unlhd H$ and gives the local choice $d_i=gj=h u^{-1}$. All choices in its $hU$ class are $d_i J'_{\sigma i}$ with $J'_j=U_{y_j}$ supplied by the diagonal $U$-table.

The missing datum after solving the quotient equation is a tuple of corrections. In the **full** $V$ solve
$$
            \sum_i\varphi(v_{\sigma i})
                =-\sum_i\varphi\big(k_i(h)^{-1}d_i\big),
                  \qquad v_j\in J'_j .
$$
Take the generator images of the $J'_j$ over the relation rows of $V$ as in §2. For solvability, in target type coordinates write
$x_i^{k_i(h)}=z_b^{s_i}$ and $y_{\sigma i}=z_b^{t_{\sigma i}}$. Then $s_i k_i(h)^{-1}d_i t_{\sigma i}^{-1}$ stabilizes $z_b$, giving
$$
         \varphi\big(k_i(h)^{-1}d_i\big)
             \equiv \varphi(t_{\sigma i})-\varphi(s_i)
                     \pmod{\varphi(J'_{\sigma i})}.
$$
Indeed the two stabilizers differ by $U$-conjugacy and have equal image in $V$. The sum on the right vanishes modulo the sum of the target stabilizer images by the affine test. That subgroup is $V_1$ in aligned coordinates and its transported image when the alignment is restored. The argument works for each chosen matching. Evaluate the solution on the actual generators of each $J'_j$. Now the tuple of $k_i(h)^{-1}d_i v_{\sigma i}$ lies in $M_0$, so $(d_i v_{\sigma i})_i\in K$. Together with $\sigma$ it supplies the corrected point lift in the required class. This verifies directly the output condition of [the original correction step](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/TermJAlg.lean#L184-L217), which also allows correction within a larger wreath product.

At the source use the homogeneous problem for $J_i=U_{x_i}$. Lift its exponent generators by ordered powers at each coordinate and include the generators of each $J_i\cap U_*$ separately. These intersections are available since $U_*\unlhd H$. Modulo their product the factors are abelian, so the exponent map surjects onto the image tuples of sum zero. The included subgroups give the full inverse image. Their inclusion is essential in general. For the dihedral group of order eight with two generating reflections, the abelianization is $C_2^2$. A basis $2e_1,2e_2$ for the exponent kernel lifts to two identities while the commutator subgroup has order two. The manuscript does include the intersections. The [empty-generator branch](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/TermJGlueAut.lean#L101-L159) also retains the free unit vectors when the target has no coordinates.

For an exchange within one type use $c,c^{-1}$ from a $U$-table entry. Their sum is zero. Products of a fixed such exchange with each of the others project onto generators of the even part of the product of the within-type symmetric groups, by pairing up transpositions in a word. With fewer than two possible exchanges this image is trivial. These lifts and the tuple kernel therefore give the full kernel on the source. Finally lift $h_0$ and $h_0u_i$ from a label coset $h_0\langle u_i\rangle$. For the corrected point maps $a_0,a_i$, the class of $a_0^{-1}a_i$ is that of $h_0u_i h_0^{-1}$ because the class map reverses products. Together with the kernel this gives [the source group for the output coset](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/TermJAlg.lean#L219-L244). On lifting a domain restriction, include its pointwise kernel by G5 75–78.

## 5. Uniformity of these calls

The permutation inputs include an identity list, so degree is paid for even with no generators. G5 compression leaves at most $f^2$ generators per subgroup of degree $f$. With at most $2q$ pieces the block matrix and the concatenated lists for row equations have polynomial size in $q,f$ and the supplied tables. Section orders in these two applications divide $(f!)^{2q}$ times a possible sign factor two. The filtration has at most the bit length of this product in steps. For $f\ge2$ all primes are at most $f$. For a [trivial covering action](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/LinAffineCallerSpec.lean#L63-L105) compare the two points directly, retaining the sign comparison when present.

Each fibre computation keeps a generating list in the original permutation action, using straight-line expressions evaluated there and recompressing. Each solved lift uses signed binary powering, with polynomially many bits by §§1–2. For induction the generator lists, coordinates, matrices and intermediate computations have bounds fixed from the current input. Witnesses can therefore be kept for the actual successive choices without any universal induction over unrestricted representatives. These estimates supply a fixed local polynomial in [the object interface](https://github.com/mahdi-jfri/GraphIsomorphismLog2/blob/e8619b6f6d1ec3be87b79aa1de09359e856e51aa/Workspace/Impl/LinObjectGlueUniform.lean#L19-L47) and G5 357–365, 411–438. The recursive count is separate. I find no outstanding rank, multiplier, induction or lift premise in these uses. No experiment or computational certificate is required for this conclusion.
