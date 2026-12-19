# Ordinary character columns at an elementary eight

## 1. Input and four local rows

Use [01, §§2–4](01-eight.md) throughout. Thus \(P\) is a Sylow subgroup of \(G\) of order eight and exponent two, all involutions are conjugate, and
\[
 H=C_G(t)=\langle t\rangle\times Y,\qquad
 Y=L\rtimes\Gamma,\qquad L={\rm PSL}_2(q),\quad|\Gamma|=g\text{ odd}.
\]
We use the signed parameters
\[
 A=\epsilon q\equiv5\bmod8,\qquad B=-(A+1)/2,\qquad
 d=(q-\epsilon)/4,\quad n=(q+\epsilon)/2=|B|.
\]
Put \(m=qn\), the number of involutions of \(L\), since the centralizer of one has order \(4d\) and \(|L|=4dm\). Write \(r=[G:H]\), the number of involutions of \(G\). All row signs below are attached to the entire character, including its degree.

Selection and projection mean [IV.2, f02:integer and f02:section](../../FinalRank/02-projections.tex). In \(L\) the selected rows, signed to have value one on all even-order elements, are four irreducibles
\[
   \lambda_0=1,\quad\lambda_1,\quad\lambda_2,\quad\lambda_3,\qquad
   (d_0,d_1,d_2,d_3)=(1,A,B,B),\quad d_i=\lambda_i(1).
                                                               \tag{1}
\]
Here and below the sign of \(1\) is positive. Indeed the selected rows are exactly the four of [III.5, r05:principal](../../RankTwo/05-four.tex). The odd average in [III.1](../../RankTwo/01-isolation.tex) on the section of an involution \(a\) is the average on \(aT\), with \(T\) the normal odd complement of \(C_L(a)\). The four rows with nonzero average are selected, and any further selected row would vanish on the entire even section. Its total sum is zero, contradicting oddness of its normalized odd sum.

The projective line permutation character minus one is irreducible by double transitivity and has degree \(q\). Its value at every even element is \(\epsilon\), by the two eigenlines of a split torus or the absence of such lines in the nonsplit case. Indeed the odd part belongs to the torus of the involution power. Multiplying this row by \(\epsilon\) gives \(\lambda_1\). Now r05:degrees gives \(d_2+d_3=-1-A=2B\) and
\[
          1+1/A+1/d_2+1/d_3=8d^2/m=1+1/A+2/B.
\]
Consequently \(d_2d_3=B^2\), proving (1).

Each row in (1) has a unique selected extension to \(Y\), denoted by the same letter, and these are all selected rows. For an involution \(a\) of \(L\), \(Y=L C_Y(a)\) by the one involution class in \(L\). The group \(Y\) also has a Sylow four and one class of involutions, so \(C_Y(a)\) has a normal odd complement by r05:local. Apply f02:cyclic. Any selected row in \(Y\) has nonzero involution value by the section theorem and the same averaging argument as in \(L\). Its restriction to \(L\) has a constituent nonzero there and f02:cyclic applies to this constituent. The values of the signed extensions are one on all even elements of \(Y\). In particular \(\lambda_1\) on \(Y\) is \(\epsilon\) times the augmentation character of its projective line. The latter affords an extension since it restricts irreducibly to \(L\). At every even element its value is \(\epsilon\), because the odd part in the centralizer of the involution power fixes each of the two eigenlines in the split case, and there are no such lines to fix in the nonsplit case. Any two extensions of a fixed irreducible restriction differ by a linear character of \(Y/L\), and even elements represent every such coset by \(Y=L C_Y(a)\), multiplying a representative of odd order in \(C_Y(a)\) by \(a\). Thus the prescribed even values identify the extension.

For a function on \(Y\) write \(v^\circ\) for its restriction to the odd-order elements, extended by zero elsewhere, and use the full group denominator in all pairings. The even elements are one section of relative size \(1/4\), since their number is \([Y:C_Y(a)]|C_Y(a)|/4\). Hence
\[
  [\lambda_i^\circ,\lambda_j^\circ]=[i=j]-1/4,\qquad
  \sum_i\lambda_i^\circ=0.                                      \tag{2}
\]
The sum vanishes by its squared norm.

The two rows of degree \(B\) are interchanged by an ordinary cyclotomic substitution. On the translations \(U\) of \(L\), the nonprincipal weights form two orbits of size \((q-1)/2\) under square scalars. Each underlying row of degree \(n\) must involve at least one such orbit by simplicity, and cannot involve two counted with multiplicity since \(n<q-1\). By (2) and the regular restriction of the projective line character minus one, they use different orbits. Choose a nonsquare in \(\mathbb F_p^\times\), still a nonsquare in \(\mathbb F_q\) since \(f\) is odd. The corresponding root substitution interchanges the orbits. It fixes the principal and projective line rows, preserves selection and interchanges the other two also on \(Y\) by uniqueness of extension. This particular use of substitution later concerns the untwisted case, so no simultaneous prescribed action on \(\Gamma\) is required.

## 2. Two possible arrays for each field character

Let \(\rho\) be the character of \(H\) trivial on \(Y\) with \(\rho(t)=-1\), and \(\theta\) any linear character of the field quotient. The selected rows of \(H\) are \(\lambda_i,\rho\lambda_i\) up to sign, directly by the odd sum. Consider
\[
     F_{ij}=\operatorname{Ind}_H^G (1-\rho)\theta(\lambda_i-\lambda_j).
                                                               \tag{3}
\]
The inducing function is supported on \(tY_{\rm odd}\), and the induced function has unchanged values there. This follows since any conjugator between two elements there centralizes their involution powers. There is no support off its conjugates. In particular \(F_{ij}\) has degree zero.

To justify the use of twists we apply f02:compatible, requiring agreement on intersections. Transport \(\theta\) to all involution centralizers. By 01 §4 the transports agree on intersections. On each centralizer take the selected idempotent with coefficients multiplied by the inverse linear character of the corresponding index. The reductions of the untwisted coefficients at common indices in \(H_i\cap H_j\), for commuting involutions \(i,j\), agree by f02:section applied at \(j\) inside \(H_i\) and at \(i\) inside \(H_j\). Both are the reduction of the idempotent for the intersection there. Thus the twisted coefficients also agree on reduction. The integral projection of f02:compatible selects every constituent in (3). This argument uses no transitivity on ordered commuting pairs.

For each such constituent \(\chi\) put
\[
    p_\chi(u)=\chi(tu)\quad (u\in Y\text{ odd}),\qquad
    p_\chi(u)=0\quad(u\in Y\text{ even}).
\]
Extend this notation by linearity to signed rows. The projection identity on the section gives
\[
 p_\chi\in\langle\theta\lambda_i^\circ:0\le i\le3\rangle,\qquad
 [F_{ij},\chi]=[\theta(\lambda_i-\lambda_j),p_\chi].
                                                               \tag{4}
\]
For the second identity the factor 2 on the section cancels the index two of \(Y\) in \(H\). The first follows by evaluating the projected restriction, a combination of \(\theta\lambda_i,\rho\theta\lambda_i\), at \(tu\). By (2) the second identity with \(i=0,\ j=1,2,3\) determines \(p_\chi\) uniquely. One more restriction, for a signed irreducible of \(G\), is
\[
                           \chi(1)\equiv\chi(t)\pmod 8.          \tag{5}
\]
Indeed \((\chi(1)-\chi(t))/8\) is the multiplicity of each nonprincipal linear character of \(P\).

For \(j=1,2,3\) let \(F_j=F_{0j}\). Their Gram matrix has diagonal 4 and off-diagonal 2 by (2) and isometry on the section. Each is integral, and has exactly four signed positions of coefficient one in the ordinary list. A lone coefficient of absolute value two is impossible by degree zero. Any two supports intersect in precisely two positions with equal signs. The only other way to obtain inner product two would be identical supports and one sign change, contrary to degree zero of the difference.

Suppose a position lay in exactly two of the three supports, say those with indices \(j,k\). Choose its sign so both coefficients are one, and let \(i\) be the third index. Then (4) gives \(p_\chi=\theta(\lambda_0^\circ+\lambda_i^\circ)\). Thus its signed trace at \(t\) is \(1+d_i\equiv2\bmod4\). If there is no position common to all three supports, they consist entirely of such pairs of shared positions. Let \(a_i\) be the sum of the two signed degrees in the intersection indexed by \(j,k\). Then \(a_j+a_k=0\) for all pairs, by degree zero. This forces \(a_i=0\), impossible by (5) since \(a_i\equiv2(1+d_i)\equiv4\bmod8\).

There are two remaining cases.

**Eight rows.** The three supports have the same common pair. Denote the resulting eight distinct signed rows by \(X_i,Y_i\), choosing signs so that
\[
 \begin{split}
    F_{ij}&=X_i+Y_i-X_j-Y_j,\\
    p_{X_i}&=p_{Y_i}=\theta\lambda_i^\circ,\\
    x_i+y_i&=M,\qquad x_i=X_i(1),\quad y_i=Y_i(1).
 \end{split}                                                     \tag{6}
\]
The second identity follows again from (4), the third by degrees. In particular \(X_i(t)=Y_i(t)=d_i\). For different twists the rows are disjoint. Otherwise a nonzero restriction to the section would belong to both local twisted selections. These are orthogonal even after cutting to that section by f02:section, since two selected extensions of the same restriction to \(L\) agree and a nontrivial linear field character cannot fix such an extension by the scalar endomorphism test. Equivalently, an ordinary \(Y\)-intertwiner would already be scalar on the irreducible \(L\)-module.

When \(\theta=1\), we take \(X_0=1_G\) since the principal row has coefficient one on each \(F_j\) by adjunction. The root substitution after (2) interchanges the two pairs with indices \(2,3\), with signs as in (6), so
\[
                          \{x_2,y_2\}=\{x_3,y_3\}.               \tag{7}
\]
The assertion does not require their two degrees to be distinct.

**Seven rows.** There is one common position \(X_0\), one position \(Y_i\) shared just by \(F_j,F_k\) for each \(\{i,j,k\}=\{1,2,3\}\), and one position \(X_i\) occurring just in \(F_i\). Choose signs to obtain
\[
 \begin{split}
     F_i&=X_0-X_i+Y_j+Y_k,\\
     p_{X_i}&=\theta\lambda_i^\circ \quad(0\le i\le3),\qquad
     p_{Y_i}=\theta(\lambda_0^\circ+\lambda_i^\circ)
                                      \quad(1\le i\le3),\\
     x_i&=x_0+y_j+y_k\qquad(1\le i\le3).
 \end{split}                                                     \tag{7a}
\]
For the trivial twist \(X_0=1_G,\ x_2=x_3,\ y_2=y_3\) by the same adjunction and substitution. Distinct twists still have disjoint supports by the local argument above.

## 3. The order equations

In the eight-row case, signed degrees in (6) satisfy
\[
 x_i\equiv y_i\equiv d_i\bmod 8,\qquad
 D_i=rd_i/x_i\in\mathbb Z,\quad E_i=rd_i/y_i\in\mathbb Z.         \tag{8}
\]
The congruences follow by restriction to \(P\), since the multiplicity of every nonprincipal linear character on \(P\) is the difference of degree and common involution value divided by eight. The integers are rational class-sum scalars. In particular each is congruent to \(r\) modulo eight.

Let \(a_G(w)\) be the number of ordered pairs of involutions of \(G\) with product \(w\), and use \(a_L\) analogously. If \(u\in Y\) is odd, each factor of a pair counted at \(tu\) inverts the product, so centralizes its involution power \(t\). Since \([Y:L]\) is odd, the pair therefore has the form \(ta,b\) or \(a,tb\) with \(a,b\) involutions of \(L\). A trivial \(L\)-factor cannot occur as the other factor would give even order to \(u\). Thus
\[
              a_G(tu)=2a_L(u)\quad(u\in L\text{ odd}),
       \qquad a_G(tu)=0\quad(u\in Y-L\text{ odd}).
\]
The coefficient formula for the square of the involution class sum gives
\[
  [a_G,F_{ij}]=\frac{r^2}{|G|}
      \left(d_i^2(1/x_i+1/y_i)-d_j^2(1/x_j+1/y_j)\right).
\]
On the other hand the section calculation identifies this pairing with
\(2|L|[a_L,\lambda_i|_L-\lambda_j|_L]/|Y|\), since the local difference vanishes on even elements. The same coefficient formula gives the latter as
\(2m^2(1/d_i-1/d_j)/|Y|\). Here the linear twist is trivial on \(L\). Consequently there is a rational number \(k\) for each twist with
\[
    d_i^2(1/x_i+1/y_i)=k+\frac{4m^2}{rd_i}\qquad(0\le i\le3).
                                                               \tag{9}
\]
Since \(d_0\ne d_1\), necessarily \(M\ne0\). Equations (8)–(9) give
\[
       d_i(D_i+E_i)=rk+4m^2/d_i,\qquad
       D_iE_i=\frac rM (rk+4m^2/d_i).
                                                               \tag{10}
\]
In particular \(rk\) is an integer divisible by \(m\), since \(A,B\) are coprime and \(|AB|=m\).

In the untwisted case write \(y=y_0,\ z=r/y\). Then
\[
       M=1+y,\qquad rk=r+z-4m^2,\qquad m\mid r+z.                \tag{11}
\]
There is no divisibility assumption concerning \(g\) and \(m\). The full twisted family uses the same \(r\) and the same \(m\).

In the seven-row case the same coefficient calculation made against \(F_i\) gives
\[
 \frac1{x_0}-\frac{d_i^2}{x_i}
   +\frac{(1+d_j)^2}{y_j}+\frac{(1+d_k)^2}{y_k}
       =\frac{4m^2}{r}(1-1/d_i).                                 \tag{12}
\]
Take the untwisted case and put \(X=x_1,\ v=y_2=y_3=(X-1)/2\).
At \(i=1\) the left side simplifies to
\[
             1-A^2/X+(A-1)^2/(X-1)=\frac{(X-A)^2}{X(X-1)}.
\]
Put \(\Delta=(A-1)/4=\epsilon d,\ Z=(X-A)/8\). Then \(Z\) is a nonzero integer by (5) and (12). We obtain
\[
         r=\frac{A n^2\Delta\, X(2Z+\Delta)}{Z^2},
          \qquad Z\text{ odd},\qquad Z\mid qnd .                 \tag{13}
\]
The numerator is odd. To see the last divisibility, if a prime \(\ell\) divides \(Z\) then it divides \(A,n\) or \(\Delta\), since \(X=A+8Z\) and \(2Z+\Delta\equiv\Delta\bmod\ell\). These three parameters are pairwise coprime. At a prime of \(n\) dividing \(Z\) the only contributing factor in the numerator is \(n^2\). At a prime of \(A\), if its multiplicity in \(Z\) exceeded that in \(A\), then \(X\) would have exactly its multiplicity in \(A\). This is impossible by integrality. The same argument applies to \(\Delta\) with \(2Z+\Delta\). In particular for every prime \(\ell\mid\gcd(n,Z)\),
\[
                   v_\ell(r)=2(v_\ell(n)-v_\ell(Z)).             \tag{14}
\]

**Correction for Part VI.** The [earlier argument](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R091/research/cfsg-transfer/HighRank/projective/02-columns.md) incorrectly applied (14) at all primes dividing \(n\). For \(\ell\mid n,\ \ell\nmid Z\) the result of (13) is \(v_\ell(r)=2v_\ell(n)+v_\ell(X)+v_\ell(2Z+\Delta)\). For example \(A=-11,n=5,\Delta=-3,Z=-3,X=-35\) give \(r=28875\) in (13), with \(v_5(r)=3\). This tests the arithmetic implication alone. No group with these parameters is asserted. Only \(Z\mid qnd\) is used in [04](04-seven.md).

## 4. Checks on the argument and bounds

The factor 2 in (3) matters twice in the calculation. The local norm multiplier is two, whereas the multiplicity calculation in (4) has no multiplier. The contribution to the \(G\)-norm of \(\chi\) from all even elements is
\[
                \frac{[G:H]}{|G|}\sum_{u\in Y_{\rm odd}}|\chi(tu)|^2
                         =\tfrac12 [p_\chi,p_\chi].
\]
Thus the value \([p_{Y_i},p_{Y_i}]=1\) in (7a) contributes only one half. It is not a contradiction. This corrects an initially tempting exclusion of the seven-row case by the norm alone. Neither the fact that \(P\) is abelian nor a height conjecture has been used to exclude it.

All ordinary and projected rows use Parts I.3, III.1 and IV.2 at the common order parameter \(|G|\). The support intersections involve only three arrays with at most four nonzero positions each. The odd field characters are indexed by \(g\le |G|\). The integer operations following (7a) involve a fixed number of signed degrees, group orders and powers thereof, with denominators removed by multiplication. The valuations in (13)–(14) can be expressed by testing divisibility by powers up to the absolute integers in question. In particular the calculation transfers to the arithmetic setting of the preceding parts without counting ideals, making choices over all groups of a given type, or an external decomposition theory.
