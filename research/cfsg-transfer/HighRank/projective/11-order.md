# The order and the eight principal degrees

## 1. Two isometries from the cyclic torus

We use [10 (1)](10-hall.md) with \(g=1\), \(q=3^f>5\),
\(V\) cyclic of order \(n=(q-1)/2\), \(F=\langle t,s\rangle\), \(N=VF\). In particular \(n\ge13\). We prove the order formula and the signed degrees in [02 (6)](02-columns.md). The comparison is [Enguehard, Ch. 3 (4)–(5), pp. 82–88](https://www.numdam.org/item/AST_1986__142-143__49_0.pdf#page=34). Here the seven-row alternative has already been excluded in [04](04-seven.md), and we use ordinary characters throughout.

The subset
\[
               \mathcal D=\langle t\rangle V-\langle t\rangle
\]
of \(N\) has disjoint translates outside \(N\). Indeed any returning conjugation carries nontrivial cyclic subgroups of \(V\) of the same order to one another by taking odd parts. Such subgroups coincide, so the conjugation is in \(N\) by 10 (1). Thus induction to \(G\) is isometric on class functions supported there, and has unchanged values there.

For each inverse pair of nonprincipal linear characters \(\alpha,\bar\alpha\) of \(V\), let \(\varphi_\alpha\) be the degree-two character induced to \(V\langle s\rangle\). It is irreducible by the action of inversion. Inflate to \(N\) and allow \(t\) to act by the sign \(+\) or \(-\), writing the resulting row as \(\varphi_\alpha^\pm\). Let \(L^\pm\) be the sum of the two linear characters of \(N/V\) with the indicated sign at \(t\). Form the virtual characters
\[
      f_\alpha^\pm=\operatorname{Ind}_N^G(\varphi_\alpha^\pm-L^\pm).
\]
Their local differences are supported on \(\mathcal D\). The two families are orthogonal, and each has Gram entries \([\,\alpha=\beta\,]+2\), indexing by inverse pairs.

We claim there are distinct signed rows
\[
   1_G,\quad W_0,W_1,W_2,\quad Z_\alpha,Z'_\alpha
\]
such that
\[
      f_\alpha^+=Z_\alpha-1_G-W_0,\qquad
      f_\alpha^-=Z'_\alpha-W_1-W_2.                              \tag{1}
\]
Indeed each norm-three vector uses three signed positions. Two in a family have precisely two positions in common, with equal signs. These pairs must be the same for the entire family. To see this, the first two supports consist of a common pair and a different third letter each. If some support avoids one of the common letters, it must use the other letter and both third letters. Then all supports lie in the resulting four-set, allowing only four different triples, whereas \((n-1)/2\ge6\). Thus each family has two common positions and a distinct further position per row. A vector in the other family has constant signed coefficient on the varying positions by orthogonality to all differences. That coefficient is zero by the size of the family. The common pairs cannot overlap in one position by orthogonality, or in both since the principal character has coefficient \(-1\) on every plus vector and zero on the minus vectors. This proves (1).

On \(\mathcal D\) each signed row on the right takes the values of its local counterpart with the sign already included in the row name. This follows by pairing against the displayed inducing functions: they span the class functions supported on \(\mathcal D\), since their two nonsingular Gram matrices have total rank \(n-1\), the number of \(N\)-classes there. The coefficients of a signed row in (1) are exactly the local coefficients in those differences. A row outside them is zero there. In particular, writing \(v\in V^\#\) and \(\varphi_\alpha(v)=\alpha(v)+\bar\alpha(v)\), the values are
\[
\begin{array}{c|rrrrrr}
  &1_G&W_0&W_1&W_2&Z_\alpha&Z'_\alpha\\ \hline
 v&1&1&1&1&\varphi_\alpha(v)&\varphi_\alpha(v)\\
 tv&1&1&-1&-1&\varphi_\alpha(v)&-\varphi_\alpha(v).
\end{array}                                                       \tag{2}
\]

## 2. The corresponding projective rows

Extend \(\alpha\) trivially on the translations in the split Borel of \(L\), identifying its torus with \(V\). Its induction \(\Theta_\alpha\) to \(L\) has degree \(q+1\) and is irreducible. Indeed the Borel has two double cosets by double transitivity. In the second one the common torus is inverted, giving no contribution to the norm since \(\alpha\ne\bar\alpha\). On \(V^\#\) the values are \(\varphi_\alpha\) by the two fixed points. On every even element they vanish by the absence of a projective fixed point. Thus the section induction
\[
        B_\alpha=\operatorname{Ind}_{H}^{G}(1-\rho)\Theta_\alpha
\]
has squared norm two. At \(v,tv\) its values are respectively zero and \(2\varphi_\alpha(v)\).

It follows from (2) that
\[
                    B_\alpha=Z_\alpha-Z'_\alpha.                \tag{3}
\]
For detail, pairing with \(f_\beta^+\) gives
\[
  \frac1{4n}\sum_{v\in V^\#} 2\varphi_\alpha(v)
                            (\varphi_\beta(v)-2)=[\alpha=\beta],
\]
and the minus pairing is its negative. Thus the coefficients at \(Z_\beta\) equal \([\alpha=\beta]\) up to a common additive constant. This integer constant must vanish by the norm bound and the number of positions. The same calculation with the opposite sign applies at \(Z'_\beta\), exhausting the norm.

For the individual involution values use the idempotent of \(\Theta_\alpha,\rho\Theta_\alpha\) at \(H\). Its coefficients vanish outside \(L\) and on even elements. On odd \(x\in L\) the coefficient is
\(\Theta_\alpha(x^{-1})/(qn)\), integral at two. In intersections for two different commuting involutions the odd elements form the torus of order \(d\) from 01 §3. On its nonidentity elements the character is zero, by the absence of split eigenlines. The transported idempotents therefore have matching coefficients at every required index. As in 05 §4, [IV.2, f02:compatible](../../FinalRank/02-projections.tex) gives that \(p_{Z_\alpha},p_{Z'_\alpha}\) are multiples of \(\Theta_\alpha\), and (3) determines their coefficients by adjunction. We obtain
\[
    Z_\alpha(t)=q+1,\quad Z'_\alpha(t)=-(q+1),\qquad
           Z_\alpha(1)=Z'_\alpha(1)=z                            \tag{4}
\]
where the common signed degree is independent of \(\alpha\) by (1).

## 3. Identification of the four principal positions

In the principal eight of 02 and 04, \(\lambda_0=1\) and \(\lambda_1=-{\rm St}\) have values \(1,-1\) at \(v\). The other two rows of (1) in 02 have equal values there, since the substitution interchanging them can be chosen to fix roots of order \(n\). Their sum at \(v\) is zero by (2) there. Hence the signed rows \(X_0,Y_0,X_1,Y_1\) have values \(1,1,-1,-1\) at \(tv\). These are precisely the four positions \(1_G,W_0,W_1,W_2\) up to signs, by (2) above and since the values at \(t\) in (4) have absolute size \(q+1\), different from all principal values. All other principal positions vanish on \(\mathcal D\).

Now \(F_{02}(v)=0\) in (6) of 02, so \(Y_0(v)=-1\). After ordering the pairs we have
\[
          X_0=1_G,\qquad Y_0=-W_1,\qquad X_1=-W_0,\qquad Y_1=W_2.
\]
Put \(y=Y_0(1),\ a=X_1(1),\ b=Y_1(1)\). By the degree relations,
\[
                    1+y=a+b,\qquad z=1-a=b-y.                  \tag{5}
\]
The position \(Y_0\) is fixed by duality, since the two rows of index zero are the common positions in the three \(F_{0j}\), and one is the principal row. Its indicator is the sign of \(y\), since the degree is odd. Both rows with index two have zero indicator since conjugation swaps the two index pairs \(2,3\), by the weight calculation of 04. As \(F_{02}\) vanishes on squares we obtain \(1+\operatorname{sign}y=0\). In particular \(h=-y>1\), since a nonprincipal underlying character of the simple group cannot have degree one.

## 4. Two equal class counts

For \(v\in V^\#\) the two counts \(a_G(v)\) and \(a_G(tv)\) of 02 §3 agree. In both cases a first factor has to invert \(v\) and lies in \(N=VF\) by 10 (1). Conversely every one of the \(2n\) elements inverting \(v\) there is an involution and gives an involutory second factor, since it centralizes \(t\). For \(tv\), the first assertion follows by taking odd parts.

Use (2)–(4) in the class-sum square for \(a_G(v)-a_G(tv)\). Only \(Y_0,Y_1\) and the \(Z'_\alpha\) contribute. Since \(\sum_\alpha\varphi_\alpha(v)=-1\), division by \(2r^2/|G|\) gives
\[
                  -1/y+q^2/b-(q+1)^2/z=0.
\]
Substitution of \(z=b-y\) gives \((b+qy)^2=0\). Thus
\[
            b=qh,\qquad a=-m,\quad m=(q+1)h-1,\quad z=(q+1)h .   \tag{6}
\]
Here \(m\) denotes the absolute degree of \(X_1\), replacing the local involution count of 02.

Take the difference of the index zero and index one equations in 02 (9). By (6) this is
\[
  1-\frac{q+1}{h}+\frac{q^2}{m}
       =\frac{(q+1)(h-1)^2}{hm}
       =\frac{q(q+1)(q-1)^2}{r}.
\]
The unsigned row underlying \(Y_0\) has constant value one on \(V^\#\). Consequently \(n\mid h-1\) by the multiplicities on \(V\). Since \(n\) is odd and \(h\) is odd, write \(h-1=l(q-1)\), with \(l>0\). We have
\[
                    rl^2=qhm,\qquad m=(q^2-1)l+q .               \tag{7}
\]
As \((l,h)=1\), \(l^2\mid qm\). A prime dividing \(l\) must divide \(q\) by the formula for \(m\), so \(l=3^j\). For \(j>f\) the exponent of three in \(m\) is exactly \(f\), impossible. If \(0<j<f\), then \(h\) is a unit at three and \(v_3(m)=j\). This contradicts \(q^2\mid r\) from 07 §4. If \(j=0\) then \(h=q\), impossible since \(y=-h\equiv1\bmod8\) by 02 (8). Hence \(l=q\).

We have now proved
\[
 \begin{gathered}
        h=q^2-q+1,\quad m=q^3,\quad z=q^3+1,\quad r=q^2h,\\
                  |G|=q^3(q-1)(q^3+1).
 \end{gathered}                                                   \tag{8}
\]
The signed degree pairs at indices zero and one are \((1,-h)\) and \((-q^3,qh)\). At indices two and three the common unordered pair is
\[
              \frac{q-1}{2}\left(-q\ \pm (q+1)3^{(f-1)/2}\right).
\]
Indeed its sum is \(1-h\) and its product by (9) of 02 is \(-qh(q-1)^2/12\), giving these two roots.

The coefficient lists in this argument have lengths bounded by the order of the corresponding groups. All induction pairings are computed on finite sets and the single projection in §2 uses the denominator \(qn\), odd here. The valuation comparison in (7) uses at most the size of the integer tested. The order in (8) is an order assertion only. Identification of the ambient group and its specified catalogue witness require further arguments.
