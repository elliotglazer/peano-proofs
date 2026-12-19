# Excluding the seven-row principal array

## 1. The sign of the first odd degree

Use [02, (1)–(14)](02-columns.md) for the **trivial** twist. Assume its seven-row alternative. Write
\[
 X=x_1,\quad v=y_2=y_3=(X-1)/2,\quad W=x_2=x_3,\quad
 S=(X+1)/2,\quad y_1=W-S.
\]
We first show
\[
                X=-\epsilon h,\qquad 7q\le h\le q^3-2q.          \tag{1}
\]

For a signed row \(\chi\) put \(\nu(\chi)=|G|^{-1}\sum_{b\in G}\chi(b^2)\). For an unsigned row this equals zero for a nonselfdual representation and equals \(1\) or \(-1\) for a selfdual representation, with \(1\) forced in odd dimension. Indeed over the ordinary splitting field of Part I.3, average the tensor-square action and take the trace of interchange on its fixed space. The identity
\(\operatorname{Tr}(\operatorname{swap}(B\otimes B))=\operatorname{Tr}(B^2)\)
follows on a matrix basis. The dimension of the fixed space is zero or one by duality and the endomorphism lemma. In the latter case interchange acts by a sign, and the negative sign would give a nonsingular alternating form on the dual space, impossible in odd dimension by taking determinants. An irreducible is selfdual exactly when its character is fixed by conjugation of roots, and \(\nu\) commutes with root substitutions.

By (7a) of 02, \(X_1\) is fixed by conjugation. Indeed the row shared by all three \(F_i\) is the principal row, and the position exclusive to \(F_1\) is unique under any substitution fixing the first two local rows. As \(X\equiv A\bmod8\), the degree is odd and \(\nu(X_1)=\operatorname{sign}X\). The rows \(Y_2,Y_3\) are exchanged by a root substitution, so have equal indicators. They are nonselfdual for \(\epsilon=-1\) and selfdual for \(\epsilon=1\). To see this, negating the translation weights interchanges the two square orbits in 02 §1 exactly when minus one is nonsquare. This describes the action of conjugation on the two extensions by uniqueness, hence on the two shared positions by (7a).

Every square in \(G\) has odd order as the Sylow two-subgroup has exponent two. Therefore \(F_1\) vanishes at all squares. We get
\[
               0=\nu(F_1)=1-\operatorname{sign}X+2\nu(Y_2).
\]
At \(\epsilon=-1\) this forces \(X>0\). At \(\epsilon=1\) a positive \(X\) would force \(\nu(Y_2)=0\), impossible. Thus the signs of \(X\) and \(A\) are opposite. In either case the unsigned character under \(X_1\) has value \(-q\) at all involutions. Its trivial multiplicity on the elementary abelian eight is \((h-7q)/8\), so \(h\ge7q\). By 02 (13),
\[
               h+q=|X-A|=8|Z|\le8qnd=q(q^2-1),
\]
which proves (1).

## 2. The second order equation

Subtract the \(i=1\) instance of 02 (12) from the \(i=2\) instance. Put
\[
 \delta=\frac{4m^2}{r}(1/A-1/B)=\frac{A(A+1)(3A+1)}r,\qquad
 T=\delta-\frac{A^2}X+\frac{(1+B)^2}v .
\]
Since \(1+A=-2B\), the difference gives
\[
 T=B^2\left(\frac4{W-S}-\frac1W\right),\qquad
            TW^2-(TS+3B^2)W-B^2S=0.
\]
All denominators are nonzero signed degrees. In particular
\[
        (TS+B^2)(TS+9B^2)=(2TW-TS-3B^2)^2\ge0.                 \tag{2}
\]
This identity uses no division by \(T\).

We claim instead that
\[
                         -8B^2<TS+B^2<0.                        \tag{3}
\]
Indeed \(1+B=(1-A)/2,\ S=v+1\) give
\[
 TS+B^2=S\delta+\frac12-\frac{A^2}{2X}+\frac{(1+B)^2}v
       =S\delta+\frac{(X-A)^2}{2X(X-1)} .
\]
Using the first order equation of 02 §3 in the form
\[
                r=A(A+1)^2(A-1)\frac{X(X-1)}{(X-A)^2}
\]
yields
\[
  TS+B^2=\frac{(X-A)^2((3A+1)X+A(A+3))}
                        {2X(X-1)(A^2-1)}.
\]
Equivalently,
\[
 -(TS+B^2)=\frac{(h+q)^2}{2h(h+\epsilon)}
                 \frac{(3q+\epsilon)h-q(q+3\epsilon)}{q^2-1}.
\]
This is positive by \(h\ge7q\) and \(q\ge5\). It is strictly less than
\[
           \frac{3q+\epsilon}{2(q^2-1)}
                          \frac{(h+q)^2}{h+\epsilon}.
\]
The second fraction increases for \(h\ge7q\), since it equals
\(h+2q-\epsilon+(q-\epsilon)^2/(h+\epsilon)\) and consecutive differences are positive. At \(h=q^3-2q\) the displayed upper bound is less than \(2(q+\epsilon)^2=8B^2\). After cancellation of \(q+\epsilon\), the required difference is
\[
  4(q^3-2q+\epsilon)(q+\epsilon)-q^2(3q+\epsilon)(q-\epsilon)
      =(q-\epsilon)\big(q^2(q+7\epsilon)-4\epsilon\big)>0 .
\]
This holds at \(q=5,\epsilon=1\), throughout that positive-sign range, and for every negative-sign case since then \(q\ge11\). This proves (3), contradicting (2).

Thus the principal array necessarily consists of the eight rows (6) of 02. No restriction on the odd field order \(g\) has entered this exclusion.

## 3. Scope and arithmetic

Conjugation and the other root substitutions concern the ordinary rows only. The indicator proof takes an additional tensor square of dimension at most \(|G|\), and the interchange and fixed-space matrices use the bounds of Part I.3. The inequalities and the square identity compare integers after multiplication by squares of nonzero denominators. The monotonicity step uses consecutive differences on the bounded interval in (1). No real square root, differential calculus or result about the heights of prime-block characters is needed. The first degree \(x_0=1\) was essential. The proof leaves the shape of a nontrivial field twist open.
