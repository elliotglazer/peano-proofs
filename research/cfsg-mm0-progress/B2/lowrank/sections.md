# Projecting ordinary characters one 2-section at a time

The lemma here extends [B3.2](../../B3/SectionAverages.md) to arbitrary centralizers. It is useful when the involution centralizer has a nonabelian simple section, or when an odd field automorphism occurs in that centralizer. We work with **ordinary** characters and the finite arithmetic conventions of [v2 §§2, 27](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex).

For any finite group $X$ let
$$
 e_X=h_X\left(\sum_{g\in X,\ |g|\ {\rm odd}}g\right)
$$
be the rational central idempotent of B3.2 §2. It selects precisely the irreducible characters for which the integer $\sum_{|g|\ {\rm odd}}\chi(g)/\chi(1)$ is odd. Denote orthogonal projection onto the selected rows by $P_X$. It preserves the lattice of integral virtual characters, and is given on class functions by $(P_X v)(g)=v(g e_X)$ with linear evaluation on the group algebra.

For a 2-element $a$ of $X$ its 2-section consists of the elements whose 2-part is conjugate to $a$. Put $C=C_X(a)$. Every such element is conjugate to $a u$ with $u\in C$ of odd order, and two such representatives are conjugate precisely under $C$.

**Projection lemma.** The operator $P_X$ preserves functions supported on any union of 2-sections. For every irreducible $\chi$ of $X$ and every odd-order $u\in C$,
$$
                     \chi(a u e_C)=\chi(a u e_X).
\tag{1}
$$
In particular, if $Y\le X$ and $w$ is supported on a union of 2-sections of $Y$ for which $C_X(a)=C_Y(a)$, then
$$
                 P_X \operatorname{Ind}_Y^X w
                   =\operatorname{Ind}_Y^X P_Y w .
\tag{2}
$$
If distinct sections used here also stay distinct in $X$, that induction preserves inner products between functions supported on these sections.

## 1. A trace with odd-order operators

Use the permutation trace calculation of B3.2 §1 with $p=2$. Suppose $T$ is a permutation of 2-power order and $M$ is a commuting idempotent, over the rationals with odd denominators, whose entries on the fixed rows and columns are zero modulo two. If $D$ has odd order $d$, commutes with $M,T$, and has entries with odd denominators, then
$$
                         \operatorname{tr}(T M D)=0 .
\tag{3}
$$
We give the extra arithmetic detail. Adjoin a primitive $d$-th root $\zeta$ and work with fractions of integral polynomials in $\zeta$ whose denominators have nonzero reduction under a chosen substitution of $\zeta$ by the root of an irreducible factor of $\Phi_d$ modulo two. Such a factor is found by searching monic binary polynomials of degrees up to $d$. The substitution is well defined on the integral polynomials by reduction modulo the monic cyclotomic polynomial. In this fraction ring every element of nonzero reduction has an inverse, by interchanging numerator and denominator. Consequently the determinant test and the cycle elimination of B3.2 §1 work as stated over this ring. In particular a polynomial in the cycle shift or its complement is invertible when the corresponding evaluation at one is nonzero after reduction.

The Fourier projectors $F_j=d^{-1}\sum_{r<d}\zeta^{-jr}D^r$ commute with $T$ and $M$. For matrices commuting with $T$, reduction and restriction to its fixed rows and columns preserves multiplication. In a matrix entry with both endpoints fixed, all nonconstant orbits of the intermediate label contribute multiples of two. Thus $M F_j$ has zero fixed block after reduction, so the cycle argument gives $\operatorname{tr}(T M F_j)=0$. Multiplying by $\zeta^j$ and summing proves (3).

## 2. Sections and centralizers

Write $L_g,R_g$ for left and right multiplication on the group basis. Take 2-elements $a,b$ and odd-order elements $u\in C_X(a)$, $v\in C_X(b)$. The operators
$$
              T=L_a R_{b^{-1}},\qquad D=L_u R_{v^{-1}}
$$
commute and have the required orders. If $a,b$ are not conjugate, $T$ has no fixed indices. Apply (3) with $M=L_{e_X}$. Ordinary column orthogonality as in B3.2 gives
$$
      \sum_{\chi\ {\rm selected}}\chi(a u)\overline{\chi(b v)}=0 .
$$
This is the kernel of the orthogonal projection up to the group-order normalization, proving the section support assertion.

Now set $b=a,\ v=u$, and put $f=e_C$. Reduction modulo two of $e_X$ on the group labels fixed by $T$ equals that of $f$. Indeed restriction after reduction preserves products of elements of the group algebra fixed by conjugation by $a$, by the same orbit argument. The sum of the odd-order elements restricts to the corresponding sum for $C$. On the integer eigenvalues for this latter sum, $h_X$ takes the values of $h_C$ modulo two. To justify this last passage **in the group algebra**, one can take a common interpolation polynomial for $X$ and $C$. Put all even eigenvalues from either list and zero in the first set, and all odd eigenvalues and one in the second. Use the formula of B3.2 §2. Its values agree exactly with the desired idempotents on both groups and the denominators are odd.

Use successively
$$
              M=L_{e_X(1-f)}R_{1-f},
         \qquad M'=L_{(1-e_X)f}R_f .
$$
Both commute with $T,D$. Their fixed blocks vanish upon reduction because multiplication by elements of $C$ keeps all labels outside $C$ outside it and the retained part of $e_X$ is $f$ after reduction. Therefore the sums over selected and unselected rows, respectively, of
$$
          |\chi(au)-\chi(au f)|^2,\qquad |\chi(au f)|^2
$$
are zero by (3) and column orthogonality. The rational sum-of-squares test by all primitive substitutions in B3.2 §3 gives pointwise vanishing. This is (1).

For $a\in Y$ satisfying the centralizer equality, apply (1) to each constituent of $\chi|_Y$ and to $\chi$ in $X$. This gives
$$
                P_Y(\chi|_Y)(a u)=(P_X\chi)(a u).
$$
Taking inner products with $w$ and using reciprocity and self-adjointness proves (2). If distinct sections stay distinct, two members of the supporting set conjugate under $X$ are already conjugate under $Y$, and their centralizer orders agree. The induction formula therefore extends their values unchanged by conjugacy and gives zero elsewhere. The class-size formula proves the isometry assertion.

## 3. An odd normal kernel and an odd cyclic extension

For $O\triangleleft X$ of odd order, projection of an inflated class function is the inflation of its projection in $X/O$. Indeed an element has odd order if and only if its image does. Thus the integer in the selection test is multiplied by $|O|$. Moreover every selected row of $X$ kills $O$. On an irreducible representation not killing $O$, the average of $O$ is zero because the fixed space is invariant, and the sum of all odd-order elements is a sum of entire $O$-cosets.

There is another useful test. Let $Y\triangleleft X$ have odd cyclic quotient of order $g$. Suppose $\chi$ is an invariant irreducible character of $Y$ with $\chi(a)\ne0$ at some 2-element $a$ of $Y$, $C_X(a)$ has a normal odd complement $K$ and $X=Y C_X(a)$. Then exactly one irreducible over $\chi$ is selected in $X$ if $\chi$ is selected in $Y$, and none otherwise.

Indeed $\chi$ extends by intertwining a representation with its transform by a lift of a generator. The $g$-th power of the intertwiner differs from the matrix of the $g$-th power of the lift by a scalar by Schur's lemma. Rescale to remove that scalar. Equivalently use the finite multiplicity argument below to avoid any root extraction outside the ordinary character field. The $g$ twists by quotient characters are inequivalent by Schur's lemma, and account for the entire induction by dimensions. By B3.2, summing their selected values at $a$ gives the average of the induced character on $aK$. Since $C_Y(a)$ has odd complement $K\cap Y$, if $K$ maps onto $X/Y$ this is
$$
       \frac{1}{|K\cap Y|}\sum_{u\in K\cap Y}\chi(a u).
$$
Surjectivity holds since $X=Y C_X(a)$, the quotient $X/Y$ is odd and $C_X(a)/K$ is a 2-group. Thus B3.2 gives exactly the claimed count by division by $\chi(a)$.

Here is the finite multiplicity argument. In any irreducible over $\chi$ the restriction to $Y$ consists of copies of $\chi$ by the orbit of the isotypic spaces. On $V_\chi\otimes W$ a lift of the generator acts by an intertwiner tensored with a single operator on $W$, by Schur's lemma. If $\dim W>1$, any nonscalar such operator on $W$ itself gives a nonscalar endomorphism commuting with $X$, while a scalar operator leaves every proper nonzero summand invariant. Both are impossible, proving multiplicity one. The twists and dimension count proceed as above.

All projection and reduction calculations here use bounded lists of group labels and entries over the finite cyclotomic arithmetic of v2. The Fourier order in §1 for the uses in §2 divides $|X|$. The idempotents use at most $2|X|+2$ eigenvalues. This proof needs no infinite extension of a residue field, and the block elimination has the finite trace bounds of B3.2 §4.
