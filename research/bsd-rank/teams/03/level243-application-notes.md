# Applying the common base to level 243

The cubic variable called \(T\) cannot serve as the common base. For example the middle field is \(k(z^{1/9})\), while \(T^3=D(z)\) supplies just the first inverse Frobenius step. At a leaf there may also be a constant leading residue of \(T\). The right approach is to take a different ordinary projection on each type of component, then interpolate poles before adding the projections. The temporary coordinates used here are the scaled \(T\) or its transform at the outside, \(C\) on the middle, \(V_2,V_3\) at the four rational branches, and \(X\) on each leaf. These are rational functions on the original field over the chart constants even though some of the annular coordinates are only algebraic there.

For the middle this uses the rational choice of \(b_0\), possible away from finitely many poles. The relation \(\bar C^3=-\bar b_0/\bar g\) has right side outside \(k(z)\), since \(\bar b_0^3=\bar P/\bar g\) and \(\bar P'\ne0\). It is therefore outside the cubes in \(k(z^{1/3})\). The same test on the rational branches uses the nonzero derivatives of \(Z^2\) in \(R\) and of \(\bar P_1(S)\) in \(S\). On each leaf the chosen affine variable has separating cubic ordinate equation, even though its pole at infinity has order divisible by three.

The section argument is insensitive to isolated poles of a temporary coordinate. We require finitely many general centers, chosen separately on each component. For example on the \(S\)-branch one can omit \(W=0\) for this choice, without losing the ordinary disks at these residues from the chart calculation. Every selected point is in its own disk by the original order and residue splits. Distinct sheets use the independent labels over \(\bar\lambda=-1\). The critical values themselves distinguish the remaining branches, followed by \(G\) or \(S\) for the new leaves.

## Equalizing the number of poles

Initially one can equalize \(d_va_v\) by increasing the relative pole bounds \(a_v\) sufficiently to reach a common multiple. This gives a needlessly large number of sections. Instead fix the first \(b=d_va_v\) linearly independent columns. Each new column can be chosen outside all their proper coordinate hyperplanes since the row functions remain independent on reduction. Its relation with those first columns has all coefficients units on that support. Take any desired number \(M-b\) of these relations, then combine them with weights \(1,r,r^2,\ldots\). Every coefficient is a nonzero polynomial in \(\bar r\), so only finitely many residue values need be excluded. It follows that any common \(M>\max b\) is attainable. Taking the first such \(M\) congruent to one modulo three also makes \((2+21n)M\) prime to three.

## Independent differential calculation

A check independent of the interpolation uses orders of a meromorphic differential. On the two-label line \(t\) the first cube root has index three at the simple zeros and poles of
\[
 r=(t-1)(2t+1)(t+2)/(t(t+1)).
\]
The next radicand has order four or \(-2+6j\) at their lifts and so again has index three. The only other candidates have \(r^2=-27\). Here
\[
        r^2+27=4(t^2+t+1)^3/(t^2(t+1)^2)
\]
has order three. Thus \(s^3+27\), and also \(s+3\) when it vanishes, have orders divisible by three. These points add no ramification.

For the independent labels the \(t\)-map to \(\lambda\) has orders one and three in each cusp fiber, supported on precisely the same six points. The index \(f=d/2\) of the independent cover is prime to three. Thus over each of these six points the generic final field has \(n/f\) points of index \(9f\) over the \(t\)-line. For \(\mathrm dt\) the total order on this field is
\[
         -2\cdot9n+6(n/f)(9f-1)=36n-6n/f.
\]
This calculation uses local differentiation of the ordinary characteristic-zero parameters, including the pole at infinity.

On the special side each outside field has its own separating coordinate inherited from the Legendre field by taking inverse Frobenius. Its differential has total order \(-2n+3(n/f)(f-1)=n-3n/f\) by tame differentiation. Each rational component contributes \(-2\). Each elliptic leaf contributes zero, since for \(Y^3+Y=cX^2\) the differential \(\mathrm dX\) is regular and nonvanishing on the affine part and \(\mathrm dY=2cX\,\mathrm dX\) gives order zero for \(\mathrm dX\) at infinity. Here \(Y\) has pole order two and \(X\) pole order three. Counting one additional allowed simple pole on each branch of each of the \(22n\) nodes yields
\[
 2(n-3n/f)-2(5n)+2(22n)=36n-6n/f.
\]
The two totals agree. This is a check of the component list, independent of any assertion that such a match alone would prove the disk and annulus coverage. The separating-function theorem uses neither total.
