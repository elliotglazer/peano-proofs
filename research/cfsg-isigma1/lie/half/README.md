# Finite point formulas for the four half-Frobenius branches

Working calculation, 18 December 2026 UTC. Source [TauCeti at 8da081f](https://github.com/TauCetiProject/TauCeti/tree/8da081f38942c3b2b4930ac863f772106d6ef9d8). The task here is evaluating the actual catalogue candidates. This is a paper reduction with reproducible finite linear algebra, outside any verified release.

**Result.** At every valid input in these four branches one can construct a multiplication table for the specified candidate by primitive recursion. The half map has an explicit point formula in each case. For the three varying families [the candidate has at least $q$ elements](order.md), bounding the index search from an input group order. The same 26-dimensional formula works for both $F_4$ entries. The exceptional characteristics in the table are part of the constructions.

| Index | Native matrix model | $p$ | $n$ | Exponents $e_i$ in native order | $m$ | Ambient field for fixed matrices |
|---|---|---:|---:|---|---|---|
| Suzuki | standard symplectic $C_2$ | 2 | 4 | $(2,1)$ | $\ge 1$ | $\mathbf F_{2^{2m+1}}$ |
| Ree $G_2$ | short-root module | 3 | 7 | $(3,1)$ | $\ge 1$ | $\mathbf F_{3^{2m+1}}$ |
| Ree $F_4$ | short-root module | 2 | 26 | $(1,1,2,2)$ | $\ge 1$ | $\mathbf F_{2^{2m+1}}$ |
| Tits | same $F_4$ module | 2 | 26 | $(1,1,2,2)$ | 0 | $\mathbf F_2$ |

See the [index restrictions](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Index.lean#L108-L132), [characteristics](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Index.lean#L312-L319), [field exponents](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Index.lean#L445-L455), [branch selection](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Assembly/LieType.lean#L70-L79), [candidate definition](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Assembly/LieType.lean#L256-L258) and [fixed-point quotient](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/FixedPointCandidate.lean#L50-L58). The assembly labels Suzuki by $B_2$ and actually uses [the symplectic module](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/TypeB/Two/Basic.lean#L155-L164). The exponents are in its own order. The other modules are [Ree $G_2$](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/ReeG2/Carrier.lean#L103-L110), [Ree $F_4$](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/ReeF4/Carrier.lean#L108-L116) and [Tits](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Tits/Carrier.lean#L83-L90).

## Q1. The point formulas

All indices start at zero. Write $k=\overline{\mathbf F}_p$, and let $D_{a,b}(g)$ denote the two-by-two minor using ordered row pair $a$ and ordered column pair $b$. For this paragraph pairs such as $03$ mean $(0,3)$.

**Suzuki.** Put $a=(01,03,23,12)$. Then
$$
\tau(g)_{ij}=D_{a_i,a_j}(g).
$$
This is the [pair list](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/LinearAlgebra/Matrix/GeneralLinearGroup/Symplectic/SpecialIsogeny.lean#L124-L128), [matrix definition](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/LinearAlgebra/Matrix/GeneralLinearGroup/Symplectic/SpecialIsogeny.lean#L164-L171) and [carrier transport](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/Symplectic/StandardCarrier/SpecialIsogeny.lean#L70-L86).

**Ree $G_2$.** Put $a=(01,02,14,15,25,46,56)$ and set
$$
C_{b,j}= D_{b,a_j}(g)+[j=3]D_{b,24}(g),
\qquad \tau(g)_{ij}=C_{a_i,j}-[i=3]C_{06,j}.
$$
Both corrections matter in characteristic three. See [the signed minors](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/G2/ShortRoot/SpecialIsogeny.lean#L84-L123) and [carrier identification](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/G2/ShortRoot/PrimeField/SpecialIsogeny.lean#L367-L387).

**Ree $F_4$ and Tits.** Use the [26-row table](f4-formula.tsv) with columns `projection` and `lift` giving lists $P_i$ and $L_i$. Decode each integer $26a+b$ as the pair $(a,b)$ with $0\le a,b<26$. Then in characteristic two
$$
\boxed{\displaystyle
\tau(g)_{ij}=\sum_{(a,b)\in P_i}\ \sum_{(s,t)\in L_j} g_{as}(g^{-1})_{tb}.}
$$
For example $P_{12}$ uses the first three diagonal entries, and $P_{13}$ uses the diagonal entries numbered two and three. All signs are positive. The source defines the endomorphism by [the represented quotient](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/F4/ShortRoot/PrimeField/QuotientSpecialIsogeny.lean#L309-L326). We identify this short formula with it on every geometric point in Q3, using [the signed root action](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/F4/ShortRoot/PrimeField/QuotientSpecialIsogeny.lean#L353-L367) and [the reversal and exponents](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/F4/ShortRoot/Quotient/Pinning/Basic.lean#L28-L34).

## Q2. Why generation holds on the actual points

Three ingredients are [H3–H5 for equations](../../editor/04-integral-closure.md), [L1 for projection and LW for words](../bounded-words.md), and the finite checks below. Denote a signed simple root letter by
$$
x_{\epsilon i}(t)=I+tA_{\epsilon i}+t^2 B_{\epsilon i}.
$$
The [certificate](half-certificate.json) stores the entries as integers. The source references for their extraction are in Q5. Over $\mathbb Z$ the matrices satisfy $A^2=2B$ and $AB=BA=B^2=0$, checked separately for every letter. Expansion gives $x(t)x(u)=x(t+u)$. In particular the inverse is $x(-t)$. The determinant is one since its polynomial has a polynomial inverse and constant term one. In characteristic two the integral $B$ is retained even when $A^2$ reduces to zero.

With $w_i(t)=x_{+i}(t)x_{-i}(-t^{-1})x_{+i}(t)$, the exact Laurent identity
$$
w_i(t)w_i(-1)=\operatorname{diag}(t^{\lambda_{ji}})_j
$$
holds over the integers. Here $\lambda_{ji}$ is the entry of the weight table at row $j$, column $i$. The identity is checked by coefficient multiplication for every node in [half.py](half.py). Multiplication over the nodes gives the entire weight torus by root words. This use of generators retains the independent torus parameters.

### The two prime-field models

Ree $G_2$ uses [the reduced generator maps](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/G2/ShortRoot/PrimeField/Carrier.lean#L100-L123) and [their maximal common Hopf ideal](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/G2/ShortRoot/PrimeField/Carrier.lean#L171-L184) in characteristic three. Ree $F_4$ and Tits use [the reduced generator maps](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/F4/ShortRoot/PrimeField/Carrier.lean#L94-L117) and [the generated carrier](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/F4/ShortRoot/PrimeField/Carrier.lean#L150-L157) in characteristic two. In particular [the distinction for $F_4$](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/F4/ShortRoot/PrimeField/Carrier.lean#L17-L28) must be respected. The universal identity ideal is formed over the indicated prime field in both cases.

Let $W$ be the subgroup generated by the signed letters over $k$. By LW it is closed with finite equations and each element is given by a word of length at most $2n^2$. The defining prime-field Hopf ideal consists of the polynomial identities on all words in independent parameters, by H5. Including the weight torus does not change these identities by the Laurent computation. A point in $W$ therefore satisfies the defining ideal.

Conversely, take any equation of $W$ given by LW. Its coefficients lie in a finite extension of the prime field. Write the polynomial as $\sum_j c_j f_j$ in a basis of that extension with $f_j$ over the prime field. Substitute any word in independent variables. The result is a polynomial identity by the grid test, after clearing determinants if necessary. The word entries have prime-field coefficients. Linear independence gives each substituted $f_j=0$ coefficientwise. Thus each $f_j$ belongs to the H5 ideal, and every geometric point of the carrier satisfies the given equation. This proves equality. The word parameters may lie in a larger finite extension than the matrix entries.

### The integral symplectic model

Here the source uses [the integral toral closure](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/Symplectic/StandardCarrier/Scheme.lean#L83-L97), with [membership by its defining ideal](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/Symplectic/StandardCarrier/Scheme.lean#L237-L252). Over the integers set $J=\bigl(\begin{smallmatrix}0&I_2\\-I_2&0\end{smallmatrix}\bigr)$. Its form equations $R(g)=g^\top Jg-J=0$ give a Hopf ideal since $R(gh)=h^\top R(g)h+R(h)$ and $R(g^{-1})=-g^{-\top}R(g)g^{-1}$. The four displayed elementary root matrices in Q5 preserve this form over $\mathbb Z$, as do diagonal matrices with reciprocal coordinate pairs. By maximality of the common Hopf ideal the form equations hold on the integral carrier, hence on all its points after reduction.

For the converse over a field, write $e_0,e_1,f_0,f_1$ for the paired coordinates. The signed short-root letters give elementary shears in $\operatorname{diag}(A,A^{-\top})$, and the long node gives scaling on the second coordinate by the Laurent identity. Together they give every $A\in\mathrm{GL}_2$ by elementary row reduction, since the shears also give a signed swap. Conjugating the long-root letters by these transformations gives all upper and lower block shears with symmetric off-diagonal block $S$. Indeed one gets scalar multiples of $vv^\top$ for each nonzero $v$ and these span the symmetric matrices, using the two unit vectors and their sum. This works also in characteristic two.

Use these operations to reduce a symplectic matrix. For its first column $(u,v)$ arrange $u\ne0$ by an upper shear if necessary, then make $u=(1,0)^\top$ by the general linear block. A lower shear with first column $-v$ in its symmetric block now makes this column $e_0$. The column paired with it has form $(u',v')$ with $v'_0=1$. An upper shear fixing $e_0$ makes $u'$ zero by choosing a symmetric matrix sending $v'$ to $-u'$ (set its bottom-right entry to zero and solve the two equations). A general linear block with $A$ upper triangular, diagonal entries one and first row $(v')^\top$ then takes this column to $f_0$ while fixing $e_0$. What remains acts on $e_1,f_1$ by a determinant-one two-by-two matrix, reduced by the two long-root shears and their diagonal products. All these letters belong to the integral carrier on field points. This proves the converse and gives the required geometric generation independently of a general reduction theorem. Compare [the field result in TauCeti](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/Symplectic/StandardCarrier/Symplectic/Basic.lean#L130-L151).

## Q3. A finite check of the half maps and their squares

Let $V=k^n$ and $r$ be the number of nodes. For the symplectic and $G_2$ modules use the action $D(g)A=gAg^\top$ on matrices, and for $F_4$ use $D(g)A=gAg^{-1}$. Both are representations. A row in the `basis` section of [the certificate](half-certificate.json) is a pair $(A_s,v_s)$ of a matrix and a column, stored as lists of triples (row, column, value). The pivot $b_s$ is the first nonzero position of $A_s$ in row-major order. Set $U=\langle A_s\rangle$ and define
$$
P(A)=\sum_s A[b_s]\,v_s\qquad(A\in U).
$$
The following assertions are finite checks on that list.

1. The pivot columns are an identity matrix, so the first projection of the pair span is injective. There is a pair with $v_s$ equal to each coordinate vector. Thus $P(A_s)=v_s$ and $P$ is onto. The three dimensions of $U$ are 5, 14 and 52 respectively.
2. For each sign, node, and row, with $z$ an indeterminate and $\bar i=r-1-i$,
$$
D(x_{\epsilon i}(z))A_s\in U[z],
\qquad
P(D(x_{\epsilon i}(z))A_s)=x_{\epsilon\bar i}(z^{e_i})v_s .
$$
For the first test reconstruct the matrix from its pivot entries and compare. In the conjugation case the inverse is $x_{\epsilon i}(-z)$. The degrees are at most four on the matrix side and at most six on the column side.
3. For the first two modules set $E_{ab}=e_a e_b^\top-e_b e_a^\top$. A lift of $e_j$ is $E_{a_j}$, adding $E_{24}$ also for $G_2$ at $j=3$. The linear functionals on $U$ are precisely the row pair evaluations in Q1, with the subtraction at $i=3$ for $G_2$. These are tested on the basis and lifts by [half.py](half.py). For $F_4$ the first row with $v_s=e_j$ provides a lift of $e_j$. Its support is $L_j$, and the pivot positions whose vectors have nonzero coordinate $i$ are $P_i$ of Q1. The [second check](replay.py) verifies the entire 26-row table against these lists.

Consequently $U$ and $\ker P$ are invariant under every letter and hence under every point of the actual carrier by Q2. The induced action on $V$ is a homomorphism $\tau$ independent of the chosen word. Explicitly its column $j$ is $P(D(g)A)$ for any lift $A$ of $e_j$. This yields exactly Q1. By step 2,
$$
\tau(x_{\epsilon i}(t))=x_{\epsilon\bar i}(t^{e_i}).
$$
The map takes values in the carrier by Q2. Since $e_i e_{\bar i}=p$, the square on every letter is entrywise $p$-th power. This agrees on every product, yielding $\tau^2(g)=g^{[p]}$. No assertion about squaring an unrestricted matrix outside the carrier is used.

In particular for $F_4$, the source homomorphism in Q1 and the computed one send every signed simple-root letter to the same value. The proof of Q2 is what lets this identify them on every geometric point, including in characteristic two. This comparison uses the source's named pinning theorem. The finite proof of the square above is independent of the source's group-scheme proof of the square.

## Q4. Finite field and table algorithm

The [Suzuki](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Suzuki/Basic.lean#L120-L171), [Ree $G_2$](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/ReeG2/Basic.lean#L114-L130), [Ree $F_4$](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/ReeF4/Basic.lean#L96-L110) and [Tits](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/GroupTheory/SpecificGroups/CFSG/Tits/Basic.lean#L38-L57) definitions give $S=\tau^{2m+1}$, with Tits taking $\tau$ itself. Thus
$$
S(g)=\tau(g^{[p^m]})=\tau(g)^{[p^m]},
\qquad S^2(g)=g^{[q]},\qquad q=p^{2m+1}.
$$
The commutation also follows from $\tau^2=\mathrm{Fr}_p$. Every fixed matrix has entries satisfying $T^q=T$. These form the unique field with $q$ elements inside $k$. Indeed the polynomial is separable and its $q$ roots in a splitting field are closed under field operations. A splitting field is computed by at most $q$ successive root adjunctions of degree at most $q$ as in L1. Taking the set of roots gives a finite table.

Enumerate all $q^{n^2}$ matrices, rejecting singular ones. For Suzuki impose $g^\top Jg=J$. For the other branches use the finite formula of Q2. For example, enumerate signed node lists up to length $2n^2$ and test for geometric parameter values giving the specified product using L1. These bounds are 98 for Ree $G_2$ and 1352 for the two $F_4$ candidates. The coefficients of the existential test lie in the finite field, but the quantification uses the algebraic closure. A positive test may require a witness over a larger field.

Among surviving matrices impose $\tau(g)=g^{[p^{m+1}]}$. Over $\mathbf F_q$ this is equivalent to $S(g)=g$ by applying the inverse of the $p^m$-power Frobenius. In particular the Tits computation is over $\mathbf F_2$ with $\tau(g)=g$. The exact fixed subgroup is now a finite list. Take its commutator subgroup by closure under products and inverses of the list of commutators. At most the group size many strict insertions can occur. Find the center **of that commutator subgroup** by pairwise checks, and take its cosets using least representatives. This is the prescribed table for all four candidates. No perfectness assumption is needed, even at the Tits entry.

All loops have numerical bounds from the input and previously computed data. Matrix inversion, entrywise powers, enumeration and finite-field elimination are primitive recursive. The rank, word and coefficient bounds used in Q1–Q3 are independent of $m$. With finite history codes each loop uses bounded checks, giving the proposed $I\Sigma_1$ translation. This supplies the candidate from a given valid index. The [order argument](order.md) bounds the three varying parameters. Simplicity, exhaustiveness and translation of the entire Lean development to arithmetic are outside these conclusions.

## Q5. Source details and checks

* In the symplectic branch [the positive matrices](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/LinearAlgebra/Matrix/GeneralLinearGroup/Symplectic/SpecialIsogeny.lean#L359-L375) are $I+t(E_{01}^{\rm mat}-E_{32}^{\rm mat})$ and $I+t E_{13}^{\rm mat}$ with $E_{ij}^{\rm mat}$ the elementary matrix. [The negative matrices](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/LinearAlgebra/Matrix/GeneralLinearGroup/Symplectic/SpecialIsogeny.lean#L417-L435) are their transposes. See also [carrier pinning](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/Symplectic/StandardCarrier/SpecialIsogeny.lean#L161-L192) and [the weights](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/Symplectic/StandardCarrier/Basic.lean#L151-L165). The diagonal entries used for the two parameters are $(t, t^{-1}, t^{-1},t)$ and $(1,t,1,t^{-1})$.
* For $G_2$, [raising and lowering tables](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/G2/ShortRoot/Basic.lean#L92-L120), [divided squares](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/G2/ShortRoot/AdmissibleLattice.lean#L142-L150), [the weights](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/LinearAlgebra/RootSystem/SimplyConnectedRootDatum/G2/ShortRootWeight.lean#L29-L34) and [the polynomial expression](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/G2/ShortRoot/IntegralToralClosure/Basic.lean#L458-L476) give the four matrices. See [the reduced root identification](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/G2/ShortRoot/PrimeField/PointsFunctor.lean#L403-L418), [the reduced torus identification](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/G2/ShortRoot/PrimeField/PointsFunctor.lean#L559-L575) and [the exponent convention](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/G2/ShortRoot/PrimeField/SpecialIsogeny.lean#L139-L148).

* For $F_4$, [the step convention](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/F4/ShortRoot/Basic.lean#L84-L94), [the eight tables and their assembly](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/F4/ShortRoot/Basic.lean#L126-L209), [the weights](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/LinearAlgebra/RootSystem/SimplyConnectedRootDatum/F4/ShortRootWeight/Basic.lean#L62-L73) and [the polynomial expression](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/F4/ShortRoot/Carrier.lean#L398-L414) give the eight matrices. See [the reduced root identification](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/F4/ShortRoot/PrimeField/PointsFunctor.lean#L131-L145), [the reduced torus identification](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/F4/ShortRoot/PrimeField/PointsFunctor.lean#L176-L190) and [the integral torus formula](https://github.com/TauCetiProject/TauCeti/blob/8da081f38942c3b2b4930ac863f772106d6ef9d8/TauCeti/Algebra/Lie/F4/ShortRoot/Carrier.lean#L466-L474). The first two nodes are long. The divided squares at short nodes must be imported before reducing coefficients.

[half.py](half.py) reads the weight and step data directly from the pinned $G_2,F_4$ sources, with the two elementary symplectic matrices and the single-entry $G_2$ divided squares transcribed. It regenerates [the certificate](half-certificate.json) deterministically. The search starts from the indicated lifts in the two minor cases and from $(A_{+0},e_{10})$ in $F_4$. It closes their span under coefficients of the linear pair transformations from Q3, inserting a row only when rank increases. Verification is independent of how this list was found. In particular the successful seed choice need not be assumed as a theorem.

[Coefficient check output](half.txt). All 16 signed letters and eight Laurent torus identities passed. There were 2,024 nonconstant coefficient tests. The constant term is the input pair. Six corrupted or incomplete bases were rejected.

[replay.py](replay.py) rechecks the pivots, surjectivity and invariance directly from the certificate by a different method. It constructs the fields of orders 8 and 9, verifies their arithmetic, and substitutes every field element in the equations for every signed letter and basis row. Since the degree is at most six, interpolation proves the polynomial equations. The [output](replay.txt) records 3,992 such checks and sample word evaluations of the point formula and its square, with non-prime-field entries. These samples illustrate the calculation. Polynomial invariance and generation give the universal assertion.

Run the following from this directory with Python 3.9 or later. The source and range checks expect the pinned checkout under `../../tauceti`. The interpolation check needs only this directory.

```sh
python3 -E -B -X utf8 sources.py
python3 -E -B -X utf8 half.py
python3 -E -B -X utf8 replay.py
python3 -E -B -X utf8 order.py
```

[Source range hashes](source-ranges.tsv) use inclusive line numbers, UTF-8 and LF. [The range check](sources.py) verifies these against the indicated checkout. No Lean compilation or formal arithmetic derivation is claimed.
