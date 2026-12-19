# Three marked free pairs and the direction of the width comparison

This note checks [the matching calculation](../C.tex#L179-L389) against its uses in the four-dimensional obstruction. The accompanying [proposition and proof](free-pairs.tex) replace both applications of compatible symbols in §17 of [*PL four*](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L10913-L11551), denoted by F. The output is the inclusion from width zero, with the two marked classes already represented there. The geometric incidence data, the commutative invariant rings and the use of that inclusion require different checks.

Work in the auxiliary theory of [the four-dimensional argument](../C.tex#L46-L63) with the specified countable coefficient fields and positive presentations of the [cycle equations](../D.tex#L15-L115). The argument is uniform in the jet order, the word lengths, the individual pole bounds, and the bar and width records. Use $\Sigma^0_1$ induction on witnessed finite records. A vanishing statement on a whole cohomology group need not have this complexity. A countable ring given by terms may have only positively witnessed equality. [The prime construction](../C.tex#L65-L160) uses bits of the prime to decide equality in its quotient. It leaves equality in the original ring unchanged.

## 1. Markings, signs and the two cuts

In [F §6](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L1948-L1966) the first presentation fills four boundary components of $W$. In the other presentation $X=O\cup_Y Z$ the bars and polygon caps belong to $Z$ and the eleven **slot** tori belong to $Y$. A slot connects seams. A **match** is an exposed strip joining successive slots in a polygon. Both lists have length eleven. They are different indexing sets. I obtain the following matching from [the band identifications](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L2215-L2286), [the four slot circuits](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L2315-L2377) and [the transferred markings](../C.tex#L754-L821).

| Bar | First omitted annulus | Second omitted annulus | External match | Polygon indices in that order |
|---|---|---|---|---|
| $03$ | $0:3,6$ | $3:8,9$ | $0:5\sim3:0$ | $(0,1,0)$ |
| $12$ | $1:4,7$ | $2:4,5$ | $1:8\sim2:9$ | $(2,3,1)$ |
| $45$ | $4:1,6$ | $5:0,7$ | $4:2\sim5:2$ | $(2,0,3)$ |

On $67$ the two exposed strips $6:0\sim7:5$ and $6:4\sim7:1$ lie on polygons $0,2$. The exceptional strip is filled. Counting the rows and the two cable strips gives multiplicities $4,2,3,2$, agreeing with the circuit lengths. Every polygon occurs at a product bar.

For a product bar the annuli are on opposite ends. In the punctured square torus their marked loops $A,B$ meet once, and a boundary of the removed disk is $[A,B]$ up to conjugation and reversal. In the cap Hom the first acts by postcomposition on the target and the second by precomposition on the reflected source, as in [F §27](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L18071-L18094). Reversing a loop exchanges the two factors in $P_g=T_gT_{g^{-1}}$. Reversing one marked generator sends the commutator to a conjugate of its inverse. It may interchange $P_{AB}$ and $P_{AB^{-1}}$. These words are kept distinct throughout the marked calculation. No simultaneous cut along the two intersecting circles of the same page occurs.

## 2. From the trace relations to the invariant coordinates

For determinant-one lifts let $a,b,c$ be the traces of $A,B,AB$, and set $u=a^2,v=b^2,w=c^2,z=abc$. The commutator trace is $d=u+v+w-z-2$. The required readings are

$$
 2z=uv+w-P_{AB^{-1}},\qquad z^2=uvw,\qquad P_{[A,B]}=d^2.
$$

The rewrite $BA=(c-ab)1+bA+aB-AB$ and the two quadratic identities reduce traces to polynomials in $a,b,c$. Assign $A,a$ parity $(1,0)$, $B,b$ parity $(0,1)$ and $c$ parity $(1,1)$. Each rewrite preserves the two parities. Squared traces therefore have only monomials of types even-even-even and odd-odd-odd. In the polynomial ring these also describe precisely the invariants of independent sign changes of the two lifts. Every invariant has a unique form $f(u,v,w)+z g(u,v,w)$ because the two types have disjoint monomial supports. Conversely the readings recover $u,v,w,z$. This proves the asserted quotient relation in [F §7](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L2589-L2620). A change of sign in a lift is different from an inversion of a marked generator. For example inverting $B$ sends $z$ to $uv-z$.

The use at [F §16](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L10146-L10183) requires the same identities for the commutative series generated by the sweeps, which need not be matrices over a field. Write $\Delta_g=(T_g^2-T_{g^2})/2$. With $T_1=2$, cyclicity and [the three-variable trace identity](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L9802-L9825), substitution of $g,h,h$ gives

$$
 T_{gh^2}=T_hT_{gh}-\Delta_h T_g .
$$

In the identity for $g,h,gh$ substitute this recurrence, its version interchanging $g,h$, and

$$
 T_{g^2h^2}=T_gT_hT_{gh}-\Delta_h T_g^2-\Delta_g T_h^2+2\Delta_g\Delta_h.
$$

This gives $\Delta_{gh}=\Delta_g\Delta_h$, so $\Delta_g$ is a unit since $\Delta_1=1$. The first recurrence with $g=h^{-1}$ gives $\Delta_h T_{h^{-1}}=T_h$. Freely adjoin two square roots of $\Delta_A,\Delta_B$. They are units, with a multiplicative choice $\rho_g$ on the free words. For $t_g=T_g/\rho_g$ the recurrence gives $t_{gh}+t_{gh^{-1}}=t_gt_h$. Therefore the linear functional on the free group algebra with values $t_g$ kills every $x(g+g^{-1}-t_g1)y$, by cyclicity. In its algebra quotient use $g+g^{-1}=t_g1$ for $g=A,B,AB$. These identities yield exactly the preceding rewrite, and $P_g=t_g^2$. The coefficient of $1$ in the free extension detects the original identities. This requires no assumption of a faithful representation of the quotient and no choice of analytic square roots of Laurent series. A finite derivation can be read coefficient by coefficient with the given pole bounds, doing the free quadratic multiplications on four components.

## 3. The quotient on a page and the repeated first row

Before matching the independent coordinates of a punctured-torus page are the three series $u,v,D$ with $D=d^2$. At a fixed jet order first put

$$
 d^2=D,\qquad z^2-uvz+uv(u+v-2-d)=0,\qquad w=z^2/(uv).
$$

Here $u,v$ are units. The discriminant in $z$ is $uv((u-4)(v-4)+4(d-2))$. The norm of the last factor over the two choices of $d$ is $((u-4)(v-4)-8)^2-16D$. Under any of the marked substitutions its constant coefficient as a polynomial in the four independent base parameters is $64$. This makes the factor a unit by multiplication by its conjugate and division by the norm. Also $D,D-4,u,u-4,v,v-4$ are units at the tested locus. In particular $d-2$ is a unit. On pants the third slot is $w$, the extra equation is $z^2=uvw$, and a common invariant line would imply $(u+v+w-4)^2=uvw$. The difference still has constant coefficient $16$ after repetitions. These checks prove the relevant unit assertions of [F §7](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L2664-L2725) and [F §25](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L16186-L16232).

At order zero the two monic equations give a free basis $1,d_0,z_0,d_0z_0$. At order $j>0$ solve for $d_j$ first with multiplier $2d_0$, then for $z_j$ with multiplier $2z_0-u_0v_0$. The other terms are known from previous orders and the three input series through $j$. The latter multiplier has unit square by the displayed discriminant. On pants the basis is $1,z_0$ and the multiplier is $2z_0$. Thus no new independent auxiliary root is introduced at a positive order. The lifting algorithm works even with nilpotents in the truncated coefficient ring.

**Checking the frame quotient.** At finite order adjoin roots $a_0^2=u_0,b_0^2=v_0$ and an ordered eigenvalue $\lambda_0$ solving $\lambda_0^2-a_0\lambda_0+1=0$. Each auxiliary extension is free on $1$ and the root, or on $1$ and its centered version. Positive coefficients follow by the unit-derivative rule. In the following calculation use these series and put $c=z/(ab)$. A representative is

$$
 A_*=\operatorname{diag}(\lambda,\lambda^{-1}),\qquad
 B_*=\begin{pmatrix}p&1\\pt-1&t\end{pmatrix},\qquad
 p+t=b,\quad \lambda p+\lambda^{-1}t=c.
$$

The two linear equations are invertible. For any such diagonal frame with off-diagonals $q,r$ on the second matrix,

$$
                 d-2=-(\lambda-\lambda^{-1})^2qr .
$$

This follows by multiplying out the commutator and using $pt-qr=1$. Hence both off-diagonals are units, allowing the upper one to be fixed to $1$. The determinant-one representatives at the fixed traces are unique lifts of the projective matrices, because the traces are units. The residual simultaneous centralizer in the projective group is trivial.

There is an explicit two-open proof of the frame assertion in [F §25](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L16234-L16330). For the spectral idempotents $U,V$ of the first matrix in the chosen order, $U+V=1$ and $\det U=\det V=0$. Consequently

$$
             \det(Ue_1,Ve_2)-\det(Ue_2,Ve_1)=1.
$$

The constant entries of these determinants give a principal cover. Over either open, use the two displayed eigenvectors and then scale the second by the inverse of the upper off-diagonal. The resulting changes of frame agree up to a scalar series. For the convention of [F §21](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L13732-L13760), normalize a frame $H(s)$ by multiplying by $\sqrt{\det H(0)/\det H(s)}$ with constant term one. Replacing $H$ by $r(s)H$ now changes the result by the **constant** scalar $r(0)$. Thus the frames agree projectively in exactly the group used there.

This calculation is on coordinate functions. If two local expressions agree on an overlap, multiplying by a sufficiently large power of each corresponding defining element clears both its denominator and the overlap equality. Powers of elements generating the unit ideal still generate it by expansion of a power of their linear combination. Sum the cleared expressions with the coefficients of this identity to obtain the global expression. The same calculation detects zero. It applies to each requested function, without choosing matrix frames on arbitrary base rings.

After auxiliary extension the representative and the projective change of frame identify the pair scheme with the projective jet group over the displayed characteristic ring. The action is simply transitive on the frame coordinate. In [the regular cochain convention](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L15464-L15505), a string of $q$ arrows is now a list of $q+1$ frames. Inserting the identity as first frame contracts the augmented cochains with alternating omission differential. For coefficients, first transport to the fixed frame at each vertex. Thus the invariants are the base functions, with no higher classes on this pair chart. Descend the augmented comparison by the finite free bases, since projection to the coefficient of $1$ splits the original cochain calculation. Equivalently, for the invariant functions the ordered eigenvalue switch kills the centered-root coefficient, then each lift sign does the same. Characteristic zero permits division by two. No sign of $d$ or choice of the branch of $z$ is removed by this descent. Those are functions of the marked word readings themselves.

For varying jet order every function, cochain, product and proposed relation is at a finite stage. A later equality uses a finite relation proof at a common larger stage. Taking the largest order used and applying the finite formula there suffices, as in [F §25](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L16371-L16389). This avoids induction on the vanishing of all cohomology at all preceding orders.

## 4. Why the residue equations force constants

The descent in [F §7](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L2727-L2856) uses a finite form of algebraic dependence for lists whose lengths need not be bounded externally. An earlier draft of [C](../C.tex#L245-L272) used a shortest prefix in a replacement argument. A shortest prefix need not be computed by testing successive failures of a positive predicate. The following proof, now incorporated there, avoids such a test.

Suppose $r+1$ elements $x_i$ satisfy monic equations of degrees $d_i$ over $k(t_1,\ldots,t_r)$. A supplied nonmonic equation can be divided by its nonzero leading coefficient. Collect the equations with one common denominator $h$ having $h(t)\ne0$, and bound the degrees of all numerators and $h$ by $D$. The monomials $x^a$ with $a_i<d_i$ form a formal spanning list of length $b=\prod d_i$. Multiplication by each $x_i$ has a matrix of expressions with denominator $h$. Linear independence of the spanning list is unnecessary. Put $N=1+b(D(r+1)+1)^r$. Multiplying and padding to denominator $h^{(r+1)N}$ shows that the $N^{r+1}$ scaled expressions for $x^e$ with each $e_i<N$ have coefficient vectors on a common formal list of size

$$
                 b(D(r+1)N+1)^r<N^{r+1}.
$$

Expand the numerators into monomials of the formal $t_j$ to obtain these vectors over $k$. Elimination gives a nonzero dependence because the exponent tuples are distinct. Substitute the actual parameters and cancel the common nonzero denominator. This also works for $r=0$. Products of the finite spanning lists handle iterated algebraic extensions. In particular if two entries of a triple are dependent, one is algebraic over the field of the other, or both are algebraic over $k$. To see this, if the first entry is transcendental then a nonzero bivariate relation remains nonzero as a polynomial in the second. If the first entry is algebraic it can already be put after the second.

For the Fricke equation

$$
 U^2+V^2+W^2-UVW=\alpha U+\beta V+\gamma W+\eta
$$

two independent constants suffice. The third satisfies a monic quadratic over the other two. The replacement $W'=UV+\gamma-W$ and its inverse express either triple polynomially in the other. If two constants ever become dependent then the original pair is algebraic over at most one parameter by the preceding paragraph, contradicting that rank bound. The new coefficient order follows the permutation of variables at each step. Independence of the constants at a stored position is $\Pi^0_1$ relative to the specified fields, sufficient for finite induction by reversing a counterinterval. One can also compose the recorded inverse polynomials back to the start from any alleged bad position.

**Finite state for the descent.** Store the constants, the polynomials $S_i$ for the three squares, $P$ for the product, and each variable with nonzero linear coefficient. Check $P^2=S_1S_2S_3$, the equation, all displayed square identities and the values at zero. These tests suffice. The constants are nonzero, and the formal square roots with these constants are unique, determined at each new coefficient by division by twice the constant. The product then equals $P$ by the same uniqueness. This gives a way to work with finite equations alone. If $\gamma=0$ the new square and product are $S_1S_2-2P+S_3$ and $S_1S_2-P$. Otherwise $UV=P/W$ is rational and has polynomial square. In a relatively prime expression its denominator divides the square of the numerator, hence is a unit. Thus the polynomial operations in [C](../C.tex#L274-L318) can be performed directly on the stored entries.

Take the half-degrees of the squares, ordered $0<r\le s\le h$. The product has degree $r+s+h$. The tie $s=h$ would put that degree strictly above every other term. With $s<h$ the largest square is unique, so $h=r+s$. From $WW'=U^2+V^2-\alpha U-\beta V-\eta$ the new half-degree is at most $2s-h<h$. Thus the sum of the three **integer** square degrees bounds the number of changes until one variable is constant. No induction on a claim about all subsequent solutions is involved.

**The terminal conic.** When $U$ is constant it is transcendental over $k$. Translating $V,W$ by the center in [C](../C.tex#L320-L339) gives a binary form of discriminant $U^2-4$ equal to

$$
       \eta-U^2+\alpha U+
        \frac{\beta^2+U\beta\gamma+\gamma^2}{4-U^2}.
$$

This is nonzero since clearing the denominator gives leading term $U^4$. If either $\beta$ or $\gamma$ is nonzero the rational-square argument with $VW=P/U$ gives both variables polynomial. Otherwise a useful check avoids factorization of an arbitrary polynomial over an infinite field. Put $S=V^2,T=W^2,R=VW$, so $ST=R^2$ and $S+T-UR$ is a nonzero constant. A common divisor of $S,T$ divides the square of this constant, hence is a unit. Write $S=gS_1,R=gR_1$ with $g$ their gcd and $S_1,R_1$ relatively prime. Then $S_1T=gR_1^2$ implies $g=C S_1$ and $S=C S_1^2,T=C R_1^2$. Thus $C$ is a nonzero constant. Using the specified roots at zero gives $V,W$ polynomial. The translated form splits into two independent linear forms over the indicated algebraically closed field. Their product is a nonzero constant, so both are constant. Inverse changes now prove constancy of the starting triple.

**The actual rows.** Write $x=d_{03},y=d_{12},Y=d_{45}$ and choose the root $X$ of the reading on polygon $2$ with one of its two nonzero constants. The three triples $(a,b,d)$ are $(x,y,x),(X,Y,y),(X,x,Y)$ and $c=z/(ab)$. The four constant squares are independent over $\mathbb Q$. Independence of the four constants themselves follows by multiplying any proposed polynomial relation by all its sign conjugates, counting the original once. The product is a nonzero polynomial in the four squares. Row $03$ now has right side $a+2$ and the descent makes $x,y$ constant. For row $12$ the right side is $y+2$. The constants of $X,Y$ are independent over $\mathbb Q(y)$ since clearing any denominators would give a nonzero relation on the original constants. The descent applies even if $X$ is initially just a power series. Row $45$ then has constant coefficients in its monic quadratic for $z$, so $z$ is constant. This proves every asserted word reading constant. In particular no independent choice of a polynomial root on row $12$ was needed.

## 5. A common Laurent parameter and arbitrary denominators

In [F §17](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L11228-L11264) the coefficients have index weight $j$. Use the simultaneous denominators $f(L)+Q$ on all three product pages. For $f$ over the designated countable algebraic extension of $\mathbb Q$ substitute the four formal indeterminates $(T_0,T_1,T_2,T_3)$ according to the table and combine monomials. The test is whether some coefficient survives. This is precisely evaluation for nonvanishing at the generic pin. Independence over the algebraic extension follows also by finite algebraicity and the rank bound. For example a proposed dependence in one coordinate over the others gives algebraicity over those others after adjoining only its finitely many coefficients. If the leading coefficients already vanish there, first use the corresponding relation on a smaller list. The list of polygon parameters has fixed length four. The weight-zero condition on $Q$ and the requirement of a nonzero index in each monomial are finite tests. Products again have this form. On a regular reading every such monomial vanishes, since one index must be negative. The same family on a nonregular reading cannot in general be replaced by tests of $f$ alone.

For the implication [F §7, paired Laurent readings](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L2863-L2945) only rational $f$ on the four indicated self entries and rational $Q$ are needed. If using the shorter family on the five basic words on each page, first prove regularity for those words. Then obtain it for any additional word by its polynomial identity. This order matters because an ideal relation involving an extra coefficient could otherwise need a denominator test on that extra word.

Here are the arithmetic details of the valuation argument. Use **one** indeterminate $r$ and the subring generated over $\mathbb Q$ by all $r^j b_{g,j}$ in the selected lists. The ideal of nonzero indices misses all nonzero polynomials in the four zeroth self entries. In any purported intersection identity take the coefficient of $r^0$ in the finite Laurent polynomial. The ideal terms give exactly an allowed correction $Q$, with sign chosen by transposition. The prime and dominating valuation of [C](../C.tex#L65-L160) therefore give residues of these four entries independent over $\mathbb Q$. Every nonzero entry of nonzero index has strictly positive valuation. The local domain uses fractions with denominators outside the prime and its maximal ideal uses numerators inside. Both are enumerable using the membership bits. All nonzero rationals are units with rational inverse, so the residue field has characteristic zero.

If a negative coefficient survives, among the finitely many principal-part coefficients minimize $v(b_{g,-n})/n$ for nonzero entries after the preceding rescaling. Comparison uses only divisibility of positive powers in the valuation ring. Choose a root $\lambda^n=b_{g,-n}$ in the field on which the dominating valuation was taken. For a negative coefficient at $-m$ one has $v(b_{h,-m})-m v(\lambda)\ge0$. Thus the substitution $s\mapsto\lambda s$ makes all coefficients integral and the selected coefficient one. Positive coefficients reduce to zero. Clearing the common parameter by $t=s^{-1}$ leaves a polynomial reading with independent constant squares and a nonconstant entry, contradicting §4. Every requested Laurent product coefficient is a sum over a bounded interval given the lower bounds of the factors. The proof used a single instance of each field construction and a minimum on a finite list. It needs no choice of a valuation or pole bound simultaneously for all words.

## 6. Why the inclusion goes from old to new

The [new proof](free-pairs.tex) uses the action rules of [F §16](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L9802-L9869) and the placements of [F §17](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L11323-L11415). It replaces the search for a surviving string in the support of an unbounded complex by the following two calculations.

1. On the graded matching bar add independent polynomial letters in every gap. Two added letters multiply as polynomials, a mixed product evaluates the added letter, and the two modules act by evaluation. The original unnormalized bar is a chain summand by inclusion and evaluation. Filter by the count of original arrows. In a fixed layer simultaneous word equations now live on the ordinary tensor factors. The difference of the two actions of a symbol across an intervening polynomial bar is the boundary of signed insertion in that gap. The other required equalities hold or have locally nilpotent difference on individual factors. Additional word actions and denominator inverses need only commute with the incident symbols there. They need no extension through all outer faces. A prime avoiding a negative exterior symbol gives the impossible Laurent reading of §5. Thus a power belongs to the explicit ideal, and a finite sum of the generators with polynomial multipliers witnesses the membership. Collect killing exponents on the finitely many factors in the supplied cycle. This yields the power killing that cycle. In particular an inverse denominator has its own symbol with its **equation** in the ideal.
2. When adding a positive tuple, the cofiber uses the quotient $D=C/C'$ killing the old objects. In $B(G'_Z|_C,C,D(x,-))$, at the graded stage, insert the leading coefficient $b$ with signs $(-1)^i$. Its anticommutator with the face differential has first action $+b$, an arrow contribution $f b_{\rm source}-b_{\rm target}f$ for every arrow, and last action $-b$. For a single arrow these are the four terms after the two exterior insertions cancel their neighboring faces. The first action and arrow contributions commute and are locally nilpotent. The last one is invertible because the chosen leading coefficient is invertible modulo smaller widths. No action of $b$ is commuted past a contraction letter in $D$. A finite geometric series on a specified tensor solves the resulting equation. The differential commutes with the whole anticommutator, so injectivity of that operator makes the solution of a cycle equation a cycle. This kills the graded bar and then the original bar by the finite length correction.

The cone sign and the precise comparison with inclusion are given in [the last paragraph of the insertion](free-pairs.tex#L208-L268). For $x,y$ in $C$, the source of the composition to $C(x,y)$ is the bar with leftmost factor $C(-,y)$ and rightmost factor $C(x,-)$, restricted at the intervening objects to $C'$. The additional shift of the cone gives the old-object contractions. Once the two outside representables are contracted the cone map compares this composition with $B_0\hookrightarrow B_1$. In the intermediary word $n'\mid Y\mid v\mid Z\mid k$ the two endpoint augmentations differ by the boundary of the homotopy putting $v$ into the bar with sign $(-1)^{|Y|}$. This is precisely the direction needed in [F §17](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L11449-L11551).

The subcomplex of old words is split as a graded space by retaining those object strings. If $dz=y$ with $y$ old, take a primitive of the image of $z$ modulo old words and lift to $t$. Then $z-dt$ is old up to a supplied equality. Its old projection is the desired primitive. The tuples ordered by total width and then lexicographically form an initial segment of size at most $(M+1)^{11}$ through total width $M$. Use the largest **written** width and length, retaining zero or padded terms if necessary. There is no need to detect the last nonzero cohomology class. The induction record consists of chains, expressions for their differentials and equations with their witnesses. This establishes the direction required for pulling a proposed dependence of the two marked classes back to the width-zero bar.

## 7. Matching the scalar rings and locating the two injections

For [F §30](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L19682-L19753), first let $J_{\rm m}$ have eleven separate leg series, inverting nonzero polynomials in the zeroth term of each leg separately. Send the nine product variables to the three independent triples and the remaining two to the cable ends. After the ordinary joint fractions used there this is localization followed by a free extension of rank $4^3=64$ to $S_H\otimes J_{\rm c}$. The same notation $H$ has a different meaning in §31 of F. On the other side the map $J_{\rm m}\to J_P$ imposes the repeated polygon series, then takes the indicated fractions. Its kernel already contains $u_j-D_j$ on bar $03$ for every order $j$. The polynomial $u_0-D_0$ must never be inverted on this page. The fraction test in §5 excludes it, even though the two variables are distinct before matching.

In particular the matching tensor is a base change, with the product and cable side flat. At each order and for their union, a finite relation after localization is witnessed by one common multiplier. The free basis and clearing these multipliers show directly that tensor on this side preserves the kernel and image equations in an acyclic complex. This applies to arbitrary cochain degrees as the scalar variables have $\delta=0$. With all necessary ordinary joint fractions on $J_P$ the base change remains free over $J_P$ on the 64 monomials. The same holds after the final first-jet fractions. Thus the copy of $1$ detects the polynomial powers of the zeroth parameter of polygon $0$. Alternatively the pin evaluates that parameter to $x^2$ with first jet $1$ on every polygon. Specifying higher free coefficients zero and solving the dependent coefficients by §3 respects all localizations and certifies the same independence on any proposed relation.

The scalar injection [F §30](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L19755-L19885) then uses the separate estimates for the two comparison cofibers and for the positive-length layers. The second injection, by the empty class of $O$, is [F §31](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L20335-L20394). The comparison of the two presentations at the end of [F §31](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L20396-L20485) is

$$
 V_{\circ}\longrightarrow V_X\longrightarrow V'
       \xleftarrow{\sim} V'_0\longrightarrow V_+ .
$$

The first map fills the puncture, the second takes the simultaneous fractions, and the backwards arrow is the inclusion just proved. Both marked classes come from length-zero representatives in $V'_0$. The forward comparison out of $V'_0$ uses [the vacuum projections](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L18127-L18178), further fractions and the prescribed idempotent. A dependence at the puncture would give one on the images of $1$ and the zeroth parameter of polygon $0$ in $V_+$. This uses the two **scalar** injections and the placement identities. It does not require an injection on all classes under filling, localization or projection. The current [two-cycle interface](../D.tex#L15-L39) uses the countable algebraic closure $k$ throughout. Independence of the tested pair holds over this same $k$. A rational relation would in particular be a relation there.


## 8. Scope and version record

The mathematical inputs are the linked project arguments. The source F is the reading copy at `6edd00c8bd8b5f804e899241593ad09293353378`. Its letter and cone conventions at [3106–3146](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L3106-L3146) and [3270–3314](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex#L3270-L3314) fix all the signs above. The calculations use [C](../C-notes.md) on fields and marked geometry and [D](../D-notes.md) on positive chain data. The following SHA-256 values identify the reviewed texts. For a passage the digest is of its listed lines, including both endpoints, in UTF-8 with LF after every line. Whole-file digests are on the original bytes.

| Text | SHA-256 |
|---|---|
| [F, v1.27.0](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.27.0/pl4.tex) | `73717fffe1804ad89d16212d8a245fcab9a5a37400b8c259a1a33867fd35ac6e` |
| [C, field lemma](../C.tex#L65-L160) | `ed3ef4802d5356eba23cd3a1e0c2da43297492f883fea0286e044d9c30c6b950` |
| [C, matching and specialization](../C.tex#L179-L389) | `74d7ae1e4d44129c9336d98b1ad01a47e77c0a59f517b7eaa7a532a826f1132b` |
| [C, marked circuits](../C.tex#L754-L821) | `679565537334fbeecc54841787faa28cae081104b370fc62d07601e16911a63b` |
| [C, use at the puncture](../C.tex#L2371-L2412) | `065e1c055fced26c29938452dd93b0434651e44d5838eba27a1ac831ea848278` |
| [D, interface and finite presentations](../D.tex#L1-L220) | `51ccd502d2ddb9ee45b61af44bb1af57607e2f4ca6af1ebad9c5b120b9add0cd` |
| [D, denominator test and insertion](../D.tex#L1110-L1128) | `c44c23240c73a70a27f11b4fb77663ea5fd4e1442f3eb77cfc6f76f627e85eb3` |
| [New width comparison](free-pairs.tex) | `8c46c1c07864eabe8859e23a62d909acfbebc84c164e9bbdb2c6a88a114a884b` |

An earlier pass covered the terminal implication in C at lines 2365–2406 with digest `621c0f3570d4b023b95a254566fa2f4d3c668062efc9cf4b9939cdedf8249da2`. I checked the field in the revised passage against D. The current [terminal implication](../C.tex#L2382-L2412) uses $a,b\in k$ as in D, giving the same two-cycle test. The equality $a x+b y=d z$ therefore uses just one field on the entire history.

The finite rank calculation of §4 is incorporated in C. In D the replacement for the support argument is the complete subsection [Matching symbols and removing the positive widths](free-pairs.tex), labelled `D:support`. The reviewed D includes it immediately after the fraction calculation. The two-open calculation and the conic gcd calculation give alternative local justifications to the ones in C. The computations here are symbolic hand calculations. No numerical evidence or external program is used to infer the universal assertions.

Within this application I found no outstanding need for induction on a higher-complexity invariant. The scope of the check includes the matching, the algebraic frame quotient, the use of the sweep rules in §17, the scalar base change and the direction of the final comparison. The topological construction of the sweeps, the underlying graph-to-cochain comparison in F §24, the other lower-bound and projection lemmas of §§25–31, and the comparison of general PL presentations are separate dependencies. The [project inventory](../PROJECT.md) records their place in the argument. This note gives no separate verdict on those proofs or on the assembled four-dimensional theorem.
