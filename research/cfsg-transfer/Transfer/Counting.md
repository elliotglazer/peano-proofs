# Exact counts and inequalities in the classification

These are arithmetic transfer theorems with applications in odd order and quasithin analysis. They concern the mathematical deductions at the [pinned CFSG revision](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG). They use the record convention and fixed-argument interpretation of [General](General.md). Each theorem gives a proof in first-order $I\Sigma_1$ for each indicated deduction, with the sizes of the input structures left variable.

| Result | Scope |
|---|---|
| CN-01 | Weighted finite sums, changes of variables, moments and integer or rational inequalities |
| CN-02 | Exact ordering of the real part of a cyclotomic field by rational matrix operations |
| CN-03 | A variable finite sequence of square roots, absolute values and guarded divisions |
| CN-04 | Quadratic estimates, integral saturation and the distinction between pointwise and averaged norms |
| CN-05 | Coset sums over finite fields, including a separate cubic argument |
| CN-06 | Correlations of translated sets and the O'Nan module argument in quasithin analysis |

The field inputs are [FM-01](Fields.md) and the character inputs are [CT-01 through CT-06](Characters.md). The ordered field construction in §§2–3 needs only cyclotomic arithmetic and the elementary positive rational trace form. It does not require a presentation of the irreducible characters. Conversely §§5–6 use no ordered field beyond the rationals.

## 1. CN-01. Finite sums and inequality rules

**Theorem.** Allow finite sets, maps, masks and dependent lists as in the finite interpretation theorem. Allow weights with specified arithmetic representatives in a commutative ring, with equality and operations given by total primitive recursive procedures on valid data. For inequalities use an ordered ring with a comparison of the same kind. A fixed deduction can use the following operations uniformly in the input sizes.

1. Sum and multiply along such lists, extend by zero for sums, and change nested sums by any proved bijection of the records. A partition requires that every occurrence belong to exactly one part. Repeated labels are counted by position.
2. Pass between fibre sums and total sums. If an action preserves a weight, its sum on an orbit is the weight at a representative times the index of the stabilizer. The analogous assertion for an equivariant map with constant fibre size on each orbit uses that fibre size on the corresponding part of the target.
3. Form moments of fibre sizes and of signed weights. Strict inequalities can be carried through a sum with nonnegative weights if strictness is witnessed on at least one positive-weight entry. Equality in a zero sum of nonnegative terms forces each term to vanish.
4. Use sign-checked products, sums of squares, clearing of nonzero denominators with known signs, and guarded Euclidean division on integers. Arbitrary finite chains of these comparisons can be used if their rows and premises are supplied by the same arithmetic constructions.

**Proof.** Append the next entry and partial value to an existentially quantified list of computation records. Uniqueness on supplied completed lists follows by bounded induction. This applies also when the entries themselves are sums over earlier constructed lists. A bijection reorders a list by successive exchanges bringing the required label to the next position. A finite table of such exchanges suffices. Partition by the outer label to prove the fibre assertion. For an action, the elements carrying a fixed point of the indexing procedure to a prescribed orbit member form a coset of the stabilizer of the starting point. Count these fibres first as integers. To prove monotonicity, sum the products of each weight with the corresponding nonnegative difference. A positive summand gives a positive lower bound for the whole sum. All tests in this argument can be tabulated before induction on the partial sums.

For example, for a relation $R\subseteq U\times V$ put $r_u=|\{v:R(u,v)\}|$. For any $j\ge0$,
$$
   \sum_u r_u(r_u-1)\cdots(r_u-j+1)
   =\#\{(u,v_1,\ldots,v_j): R(u,v_i)\text{ for all }i,\ v_i\text{ distinct}\}.
$$
Here and below the factors on the left are signed integers. There is a zero factor if $j>r_u$, and the empty product is one. Choose the next distinct label by excluding the previous labels. A variable $j$ uses at most $|U||V|^j$ candidate rows. In particular a second moment may be much easier to obtain from two-point stabilizers or pair intersections than from individual fibres.

For rational weights store a signed numerator and a positive denominator. The product of the denominators of a finite list clears a sum, including the empty list. To take integer parts write $a=bq+r$, $0\le r<b$, for $b>0$, reducing the negative case to the positive case with a correction when the remainder is nonzero. For a symbolically nonnegative integer expression one may replace a signed difference by natural subtraction only after proving the sign. Divisibility and cancellation stay in the integers until the coefficient map is justified. In particular an orbit size or the order of a group can be zero in a field of positive characteristic.

The theorem is about individual valid inequalities, including variable lists generated as above. It gives no implication from successful numerical checks on an initial range of group orders.

## 2. CN-02. Ordering cyclotomic scalars

**Theorem.** For variable $N$ divisible by four, let $F=\mathbb Q[\zeta]$ with $\Phi_N(\zeta)=0$, $\bar\zeta=\zeta^{-1}$ and $i=\zeta^{N/4}$. There is a uniform primitive recursive comparison making $E=\{z\in F:\bar z=z\}$ an ordered field, with $F=E+iE$. We may arrange that $s=\zeta+\zeta^{-1}$ is at least every conjugate $\zeta^u+\zeta^{-u}$ for $(u,N)=1$. In particular $z\bar z$ is positive for nonzero $z$.

Use one common conductor for the whole finite calculation. A prescribed substitution of roots of unity must respect multiplication, powers and conjugation. Comparisons for a particular embedding need the corresponding choice of root. Permuting roots is permitted when the hypotheses and the claimed conclusion are transported along with them.

### 2.1. Finding a rational cut

The equation $\zeta^2-s\zeta+1=0$ and $\bar\zeta\ne\zeta$ give $E=\mathbb Q[s]$ and $[F:E]=2$. Use the basis $1,s,\ldots,s^{d-1}$, ending at the first dependence, and write $H$ for the monic minimal polynomial of $s$. Put $\tau(z)=\operatorname{Tr}_{F/\mathbb Q}(z)/[F:\mathbb Q]$. The rational form $\tau(z\bar z)$ is positive definite by [CT-06](Characters.md). Equivalently, lift $z$ through the idempotent for the cyclotomic factor in $\mathbb Q[X]/(X^N-1)$. The ordinary sum of squared rational coefficients is a positive constant times $\tau(z\bar z)$ by the finite geometric sums.

Let $T$ be the Gram matrix of $\tau(vw)$ on $E$ in this basis, $S$ the multiplication matrix of $s$, and
$$
                   G(x)=T(xI-S).
$$
The pencil is symmetric, $T$ is positive definite, and $\det G(x)=\det(T)H(x)$ since $S$ is the companion matrix. For rational $x$ test positive definiteness by rational diagonalization. This test is exact because simultaneous row and column operations correspond to invertible changes of variables. A zero diagonal with a nonzero off-diagonal provides a nonzero diagonal after adding a basis vector. A zero remaining block has a null vector.

At $3$ the form is positive definite and at $-3$ negative definite. Indeed $3\pm s=1+(1\pm\zeta)(1\pm\bar\zeta)$. Bisect $[-3,3]$, keeping a closed interval $[a,b]$ with $G(b)$ positive definite and $G(a)$ failing this test. Use the midpoint as the new right endpoint if its test succeeds. All intervals are nested. A crucial quantitative point is
$$
                    |H(b)|\le C(b-a)                                             \tag{1}
$$
for an explicit positive rational $C$ independent of the step.

To see this, set $B=G(b)$ and let $D$ bound the absolute values of the diagonal entries of $\operatorname{adj}G(x)$ on $[-3,3]$. For a rational polynomial $p=\sum p_j X^j$ we may always use
$$
                 M(p)=1+\sum_j |p_j|3^j .
$$
Use the largest such bound for $D$. Cauchy's inequality for the rational positive form $B$, applied to $v$ and $B^{-1}e_i$, gives
$$
              v_i^2\le (B^{-1})_{ii}\,v^{\mathsf t}Bv
                   \le\frac D{\det B}\,v^{\mathsf t}Bv .
$$
This inequality also follows by expanding the form on a vector minus its projection. Consequently $v^{\mathsf t}Tv\le d^2(\max|T_{ij}|)D\,v^{\mathsf t}Bv/\det B$ by $2|v_iv_j|\le v_i^2+v_j^2$. Some nonzero rational $v$ has $v^{\mathsf t}G(a)v\le0$. Use $B-G(a)=(b-a)T$ and cancel $v^{\mathsf t}Bv>0$ to get (1) with $C=d^2(\max|T_{ij}|)D/\det T$.

### 2.2. Exact signs and field laws

For a nonzero reduced polynomial $p$ of degree below $d$, polynomial division gives $q,r$ with
$$
                       pq=1+Hr .
$$
Put $L(p)=1+\sum_{j\ge1}j|p_j|3^{j-1}$. Factoring differences of powers gives $|p(x)-p(y)|\le L(p)|x-y|$ on the interval. Take a stage of width $h$ satisfying
$$
                 ChM(r)<\tfrac12,\qquad hL(p)<1/(4M(q)).
$$
Then $|p(b)|>1/(2M(q))$ by (1). Throughout this interval and every later one, $p$ has this sign and absolute value greater than $1/(4M(q))$ at rational points. Declare it to be the sign of $p(s)$. A zero reduced polynomial has sign zero. This definition uses finitely many rational operations. For any required positive rational width $u/v$ it is enough to take $6v+1$ halvings for $u,v$ positive integers. All identities and bounds used in the construction are proved on the finite lists of coefficients and stages.

For sums of two positive elements use a common later stage. The polynomial sum is already reduced in degree and positive at the right endpoint. For a product write $p_1p_2=p_3+Ht$ with $p_3$ reduced. The polynomial $p_3$ is nonzero by irreducibility. At a common later stage choose $Ch M(t)$ smaller than the product of the two positive lower bounds. Then $p_3$ has the sign of $p_1p_2$. Negation reverses signs and rational constants have their usual signs. These checks prove all ordered-field axioms. The decomposition
$$
                 z=(z+\bar z)/2+i\,(z-\bar z)/(2i)
$$
places both coefficients in $E$ and writes $z\bar z$ as a sum of two squares.

Finally $a\le s\le b$ in this ordering at every stage, by testing the linear polynomials at later stages, reducing rational $s$ directly if $d=1$. For each conjugate $s_u\in E$, the matrix $S$ has an eigenvector over $E$ for $s_u$. Both $G(b)$ and $T$ remain positive definite over $E$ by their rational diagonalizations. Evaluating them on that eigenvector gives $b>s_u$. Every positive element $p(s)$ has a positive rational lower bound, for instance $1/(8M(q))$ by applying the sign test also to the difference. Thus $s_u>s$ would contradict an interval narrower than such a bound for $s_u-s$. This proves the stated choice of order. Other conjugate choices can be made by substitution.

This uses no completed real field, limiting element, or unrestricted induction on a formula asserting that a set of reals has a supremum.

## 3. CN-03. Adjoining a variable finite list of nonnegative square roots

**Theorem.** Start with $\mathbb Q$, the ordered field in CN-02, or any ordered field with primitive recursive tests and operations on representatives, including inversion on nonzero entries. For a finite list of radicands, each represented in the preceding extension and proved nonnegative, the resulting ordered field has uniform primitive recursive arithmetic, comparison and inclusion of each previous field. The number of successive adjunctions can be part of the input. The same assertion holds for a finite calculation that constructs the radicands as it proceeds, using the listed arithmetic operations and tests.

### 3.1. One step without a square test

For $c\ge0$ over the current ordered field $K$, use pairs written $x=a+br$ with $r^2=c$. Use the usual pair addition and multiplication. Define signs as follows.

* If $c=0$, take the sign of $a$.
* If $c>0$, put $n=a^2-cb^2$. Take the sign of $a$ for $n>0$, the sign of $b$ for $n<0$, and the sign of $a+b$ for $n=0$ **when $a,b$ have the same weak sign**. In the remaining case $n=0$ with opposite signs take zero.

In the same-sign case of a zero norm, either both coefficients are zero or the value is $2a$. Define equality by zero sign of the difference. For a nonzero $x$ divide $a-br$ by $n$ when $n\ne0$. If $c=0$ use $1/a$. In the remaining zero-norm case use $1/(2a)$. The zero input may be assigned inverse zero for a total procedure.

For verification, if $c$ is a square, evaluate at its nonnegative square root in $K$. Comparing $a^2$ and $cb^2$ proves the displayed decisions and their compatibility with all operations. If $c$ is not a square then $c>0$ and the only pair of zero norm is the zero pair. Multiplication gives the product of norms, so the inverse formula gives a field. We check the positive cone explicitly.

For two positive elements $a+br,u+vr$ with positive norms, $a,u>0$ and $au>|cbv|$, so the product has positive sign. If both norms are negative, $b,v>0$ and $cbv>|au|$, with the same conclusion. If the first norm is positive and the second negative, $a,v>0$ and $av>|bu|$, so the radical coefficient of their product is positive and its norm negative. Interchange the inputs for the other mixed case. Negation reverses nonzero signs, hence reciprocals of positives are positive. Also $1+x>0$ for positive $x$. If $b<0$, then $a>0$ and $(1+a)^2>a^2>cb^2$. If $a<0$, then $b>0$ and either $1+a\ge0$ or $(1+a)^2<a^2<cb^2$. The case $a,b\ge0$ follows directly. Now $x+y=x(1+y/x)>0$ for positive $x,y$. The element $r$ is nonnegative in either case. This proves the order and all the claimed operations. The question whether a square root already belongs to $K$ occurred only in proving a single step.

### 3.2. Arithmetic induction

At height $j$ each representative is a binary array of $2^j$ base coefficients with the previous radicands as parameters. The displayed operations are primitive recursive uniformly in $j$. For clarity, each operation at height $j+1$ consists of a fixed bounded number of calls to operations at height $j$, plus tests and handling pairs. Expand the calls to depth $j+1$ with one fixed branching bound for all operations, retaining a marked position for intermediate results and conditional branches. The number of positions is bounded by a fixed-base exponential in $j+1$. Each step on the list of positions uses only record operations or a base procedure. This is an iteration of a fixed primitive recursive step a primitively bounded number of times. Totalize on malformed inputs by a fixed default. A variable list of elementary instructions consuming earlier results can likewise be executed by accumulating records, with canonical inclusions given by adjoining zero coefficients.

Fix a completed list of radicands passing the sign tests. At a prefix the needed assertion is the universal closure of the laws on representatives. Include congruence of equality for all operations, trichotomy, ordered ring laws, the conditional inverse law, and preservation of signs and operations by the inclusion. This is a $\Pi_1$ assertion, since a counterexample is a finite tuple of representatives with failed primitive recursive tests. The preceding one-step proof derives all these laws from the previous prefix. Classical $I\Sigma_1$ proves this induction. Indeed if a failure occurred at a supplied last height, induct on the distance back from that height using the existential assertion of failure, reaching the impossible initial failure. This avoids induction on the existence of an entire sequence of orders or of square-test oracles. The same argument justifies adjoining roots while evaluating a computation, by first constructing the full list with the specified default at a negative argument and then using the prefix laws on all valid initial segments.

Over the resulting ordered field $L$ use pairs $z=u+iv$, $i^2=-1$, with conjugation. Define $|z|=\sqrt{u^2+v^2}$ by adjoining a root when needed. Multiplicativity follows from equality of squares and nonnegativity. From $\operatorname{Re}(z\bar w)^2\le |z|^2|w|^2$ we get $|z+w|\le|z|+|w|$ by the same comparison. Every new inclusion preserves the nonnegative root by uniqueness. This gives finite sums of absolute values of variable length, even with different radicands at every entry.

### 3.3. Two scalar uses in odd order

In [Sibley's numerical inequality](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Foundations/SibleySqrtExtensionInequality.lean#L11-L22) take $x\ge4e^2+2$. Here $x-1>0$ and
$$
              (x-1)^2-4e^2x=x(x-2-4e^2)+1>0 .
$$
Thus $2e\sqrt{x}<x-1$, also for a negative $e$. The integral application follows since $4e^2+1<n$ gives $4e^2+2\le n$. Similarly in [the large degree gap](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder/LargeDegreeNumericalGap.lean#L14-L31), $P\ge5,\ k\ge3$ give $P^{2k}\ge5P^{k+2}$ and $P^k\le P^{k+2}$. Hence $(P^k-1)^2>P^{k+2}$ with $P^k-1>0$. Both deductions work over the indicated ordered fields. Only the finite substitutions are needed for transfer. A quantifier over an arbitrary complete ordered field is not supplied by these constructions.

## 4. CN-04. Bounds from quadratic forms

**Theorem.** For finite vectors over the complex pairs of §3, the identities and inequalities below transfer uniformly. For vectors of cyclotomic values, there is also a rational version using $L(z)=\tau(z\bar z)$.

For $w_j\ge0$ and $W=\sum_j w_j$,
$$
 W\sum_j w_j|z_j|^2-\left|\sum_j w_jz_j\right|^2
 =\sum_{j<k}w_jw_k|z_j-z_k|^2 .
$$
Expansion by CN-01 proves the identity even for the empty list. For $W>0$ equality in the resulting inequality requires equality of the entries with positive weights. For rational weights one may apply $\tau$ to the cyclotomic identity to replace every squared absolute value by $L$. This follows from linearity on the identity and positivity on every individual square. A general inequality valid for one ordering need not survive taking traces.

For an inner product linear in its first argument, subtract the orthogonal projection to prove Cauchy and Bessel. More generally, let $u_1,\dots,u_k$ have Gram matrix $I+e\,dd^{\mathsf t}$ for a real column $d$ and $e\ge0$. Write $b_j=\langle v,u_j\rangle$. Then
$$
       \langle v,v\rangle\ \ge\
       \sum_j |b_j|^2-\frac{e}{1+e\sum d_j^2}
                           \left|\sum_j d_j b_j\right|^2 .               \tag{2}
$$
Indeed the inverse matrix is $I-e\,dd^{\mathsf t}/(1+e\,d^{\mathsf t}d)$ by multiplication. Applying it to $b$ gives the coefficients of the projection. The difference in (2) is the squared length of the residual, so equality gives the corresponding vector identity. In the rational trace version use the equality of squared lengths before taking traces, with $d,e$ rational and a positive definite sum of squares such as the character inner product. Retaining equality is important when the resulting vector will later be evaluated away from its original support.

Two discrete deductions are useful.

* For two disjoint groups of $d$ entries of an integer vector of length $n$, each constant on its group and different between the groups, $\sum_{j<k}(z_j-z_k)^2\ge d(n-d)$. The cross pairs cost $d^2$, and each remaining entry differs from one of the groups at a cost at least $d$. For a virtual character $Z$ restricted to an abelian group $R$, take the multiplicities for $z_j$. By orthogonality and removing the identity, the sum of pair differences squared is exactly $\sum_{x\in R\setminus\{1\}}L(Z(x))$. This gives the multiplicity estimate in [the terminal character calculation, §4](../FT/final-contradiction/Characters.md).
* If an integral vector has $h$ specified nonzero entries, squared length at most $h$ forces each of them to be a unit and every other entry zero. More generally a congruence $a\equiv b\pmod m$ costs at least $\min(r,m-r)^2$ where $0\le r<m$ is the remainder of $b$ and $m>0$. Sum these costs on disjoint positions. Equality forces the smallest absolute representative at every position, with both signs possible when $2r=m$. In an orthonormal irreducible list the same statements apply to the multiplicities of a virtual character.

For nonzero integral cyclotomic $z$, [CT-06](Characters.md) gives $L(z)\ge1$. This can count the support of a virtual character. There is no corresponding general pointwise unit lower bound. In a chosen ordering one may always use $\sum_{\chi}|\chi(g)|^2=|C_G(g)|$, and hence $|\chi(g)|\le\sqrt{|C_G(g)|}$. For any subset $J$ of irreducibles this gives
$$
 \left|\sum_{\chi\in J}\chi(a)^2\overline{\chi(b)}\right|
             \le |C_G(a)|\sqrt{|C_G(b)|}.
$$
This is the precise analytic estimate after the class sum reduction in [NormPointCharacterBound](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder/NormPointCharacterBound.lean#L65-L115). For the finite-field application one can also eliminate this whole character step by §5.

As a check on the distinction, suppose an irreducible up to sign has **integer values** of absolute value at least $(p+3)/2$ on a fraction greater than $1/(3p)$ of its group, for $p>3$. Both norms give a global mean square greater than $(p+3)^2/(12p)>1$, impossible by orthogonality since $(p+3)^2-12p=(p-3)^2$. The proof of those integer values and that density is the separate step in [the support argument, §5](../FT/final-contradiction/Support.md).

## 5. CN-05. Cosets and two prescribed norms

**Theorem.** Let $K$ be a field of $M$ elements, $D\le K^\times$ of order $m$ and $D_i$ its cosets. Define $c_{ij}=|\{x\in D_i:1-x\in D_j\}|$. Then
$$
 \sum c_{ij}=M-2,\qquad \sum c_{ij}(c_{ij}-1)=(m-1)(m-2),
$$
$$
 \sum (Mc_{ij}-m^2)^2=M^3-3mM^2+2m^2M+m^2 < M^2(M-m).                  \tag{3}
$$
For a prescribed **nonzero** sum $t$, the number of pairs in any $D_i\times D_j$ summing to $t$ is a cell of this array. In particular, in a degree $n\ge3$ extension of any finite field, every pair of nonzero norms occurs for $x,1-x$ at least twice.

**Proof.** The first count partitions $K\setminus\{0,1\}$. For the second use ordered pairs of distinct points $x,y$ in the same cell. Send them to
$$
               a=x/y,\qquad b=(1-x)/(1-y).
$$
They are distinct in $D\setminus\{1\}$. The inverse is $y=(1-b)/(a-b)$ and $x=ay$, with both points and both complements nonzero. Expanding squares gives (3) since there are $((M-1)/m)^2$ cells. The last strict inequality uses $m(2M+1)<2M^2$. Divide by $t$ to obtain the count for a nonzero sum. The zero sum has $m$ solutions if $D_j=-D_i$ and zero otherwise.

For a base field of $s$ elements, [FM-01](Fields.md) gives $M=s^n$ and the norm kernel order $m=1+s+\cdots+s^{n-1}$. Its cosets are precisely the nonzero norm fibres. For $n\ge4$, if $c_{ij}\le1$ then
$$
          m^2/M-c_{ij}\ \ge\ s^{n-2}+2s^{n-3}-1\ >\ s^{n-2}.
$$
The square exceeds $M$ since $2n-4\ge n$, contrary to (3). This includes degree four.

**Cubic exception.** The individual upper bound from (3) alone allows $c_{ij}=1$ at $s=5,n=3$. For nonzero prescribed norms $A,B$, take the $s$ monic cubics $f$ with $f(0)=-A$ and $f(1)=B$. They differ by multiples of $X(X-1)$. Each of the $s-2$ other base field elements excludes one choice by being a root. At least two cubics have no root and hence are irreducible. Each divides $X^{s^3}-X$ by taking its residue field. The latter polynomial splits with distinct roots in $K$. Their two sets of three roots are disjoint, and the Frobenius product formula for $f(0)$ and $f(1)$ gives the prescribed norms. This gives at least six points in every cell.

For odd characteristic take $A=B=N(2)^{-1}$ and replace $x$ by $2x$ to obtain $a\ne1$ with $N(a)=N(2-a)=1$. This is the field input for [DoubleNormNontrivialPoint](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder/DoubleNormNontrivialPoint.lean#L21-L63). The lower degree limit matters. In degree two the same equations give $a+a^s=2$ and $aa^s=1$, forcing $a=1$. The [subsequent group calculation](../FT/final-contradiction/Field.md) uses additional hypotheses, in particular coprimality for the factorization of the multiplicative group. None is needed for (3) or the cubic argument.

All pair arrays here have at most $M^2$ positions. The cubics are indexed by one free coefficient, tested at the base field elements. Products of Frobenius powers, coset maps and root tests are on field tables. CN-01 therefore supplies the arithmetic argument even without CN-02 and CN-03.

## 6. CN-06. Correlations and the O'Nan module argument

**Theorem.** Let $A,C$ be finite abelian groups of sizes $a,s$, let $D\subseteq C$ have size $k>0$, and take $F\subseteq C\setminus\{0\}$. Set
$$
 \Delta=((A\setminus\{0\})\times D)\cup(\{0\}\times F),\qquad
 n(b,t)=|\{z\in\Delta:z+(b,t)\in\Delta\}|.
$$
If $a>\max(s+k,2+2k)$, then $n(b,t)\ge(a-2)k$ holds exactly for $(b,t)\in A\times\operatorname{Per}(D)$ where $\operatorname{Per}(D)=\{t:D+t=D\}$.

Write $\rho_{IJ}(t)=|\{x\in I:x+t\in J\}|$. Separating the first coordinates $0,-b$ gives
$$
 n(0,t)=(a-1)\rho_{DD}+\rho_{FF},\qquad
 n(b,t)=(a-2)\rho_{DD}+\rho_{FD}+\rho_{DF}\quad(b\ne0).
$$
A period gives the stated lower bound. For a nonperiod the respective upper bounds are $(a-1)(k-1)+s-1$ and $(a-2)(k-1)+2k$. The gaps below the threshold are at least $a-s-k$ and $a-2-2k$. This proves the assertion underlying [the correlation count](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/ONanCount.lean#L19-L187).

### 6.1. Unequal summands and the binary hyperplane

Suppose $V=A\oplus C$ over a finite field, $\dim A>\dim C>0$, and $X\le\operatorname{GL}(V)$ acts irreducibly. Let $R\le X$ preserve $A$, act transitively on $A\setminus\{0\}$ and fix $C$ pointwise. Every $X$-orbit in $V\setminus\{0\}$ has the displayed shape by $R$-invariance, and its $D$ is nonempty since its span is all $V$. The sets $D$ partition $C$. If there is more than one orbit, choose one with $2k\le s$. For $s\ge3$ we have $a\ge2s>\max(s+k,2+2k)$. For $s=2$ choose the orbit with $D$ the singleton consisting of the nonzero element. Then $F\subseteq D$ and every correlation at the nonzero $t$ vanishes, while $(a-2)k>0$ since $a\ge4$. Thus the same threshold works here too.

The set above threshold is $X$-invariant by change of variables. It is a proper additive subgroup containing $A$, hence containing the sum of all the subspaces $xA$ for $x\in X$. That sum equals $V$ by irreducibility, a contradiction. This proves both transitivity assertions of [O'Nan's lemma](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/ONanLemma.lean#L34-L46).

### 6.2. Completing a partial spread

Let $V$ have dimension $2r$ over a field of $q$ elements, $r\ge1$, and put $N=q^r$. Suppose there are $N$ subspaces $D_i$ of dimension $r$ meeting pairwise in zero. The set $Z$ of zero and the uncovered nonzero points has size $N$. A nonzero linear functional vanishes identically on at most one $D_i$. Exactly $N-1$ nonzero functionals vanish on none of them, by subtracting $N(N-1)$ from $N^2-1$. For each such functional its kernel has $N^2/q$ points and meets each $D_i$ in $N/q$ points. This leaves $N-1$ uncovered nonzero points in the kernel, hence the whole of $Z$ lies in it. The annihilator of the span of $Z$ therefore has at least $N$ elements, so the span has size at most $N$. Thus $Z$ itself is a subspace of dimension $r$.

### 6.3. Balanced summands

Now suppose $|A|=|C|=N\ge4$ over the binary field with the actions as in §6.1. Assume $R$ acts freely as well as transitively on $A\setminus\{0\}$, distinct members of $\mathcal C=\{xC:x\in X\}$ meet in zero, and $X_C$ normalizes $R$. Then $\mathcal C=\{C,A\}$.

There is another member by irreducibility. Each member other than $C$ is the graph of a linear map $f:A\to C$. If $f\ne0$, then for $1\ne r\in R$ its translate is the graph of $f r^{-1}$, distinct since $r^{-1}-1$ is invertible on $A$. Disjointness forces $f(r^{-1}-1)$ injective, so $f$ is invertible. The $N-1$ graph translates cover exactly the points with both coordinates nonzero. If $A$ were absent, the uncovered nonzero points would be $A\setminus\{0\}$, contradicting irreducibility. Hence $|\mathcal C|=N+1$.

The stabilizer $X_C$ preserves $[V,R]=A$, so $xC\mapsto xA$ is a well-defined equivariant map of $\mathcal C$. The only members fixed by $R$ are $C,A$, and the map sends $C$ to $A$ and never fixes a member. Thus it sends $A$ to $C$, and by equivariance its square is the identity everywhere. A fixed-point-free involution on $N+1$ members is impossible since $N$ is even. This excludes every nonzero graph and proves the assertion.

Finally in the intransitive case with $0<C<V$, $\dim A\ge2$ and the same disjointness, freeness and normalizer assumptions, a distinct translate of $C$ forces $\dim C\le\dim A$. Strict inequality is excluded by §6.1, so the balanced conclusion applies. These arguments give the remaining [three statements of O'Nan's lemma](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/LocalAnalysis/QuasithinUnique/ONanLemma.lean#L47-L113) without using cyclicity of $R$. All orbits, linear maps and dual vectors in this proof range over listed finite sets. Span is obtained by adjoining vectors until the dimension stops increasing. The counts and involution argument use CN-01.
