# A second integer verification of the three-point certificate

The input of [integer87.py](integer87.py) is the same [rational table](witness.txt) as that of the [article](../../../../../../../releases/v1.49.0/double.pdf#page=65). The verifier uses the Python standard library. Run `python -E -B -X utf8 integer87.py` in this directory. [The recorded output](integer87.txt) gives the exact subdivision counts. This note derives the bounds used by this program. It is an independent implementation within the author team.

## Values at vertices

Use $D=16h$ with $h$ dyadic. An ordinary symbol $i$ denotes the rational length $i/D$. In a knot interval put $d=i-jh$ where $j=\min(95,\lfloor i/h\rfloor)$. The six Bernstein weights have common denominator $h^5$ and numerators $\binom5a d^a(h-d)^{5-a}$. The input controls are scaled by $P=10^{17}$. Thus $Ph^5 W_k(i/D)$ is an integer vector. For the unit symbol use the distinguished vector multiplied by $h^5$ and set its length numerator to $D$. At an ordinary endpoint use the common vector from the two incident intervals. The checker compares their entries explicitly.

Write $i,j,l$ for the length numerators of three symbols. Within an oriented term put $T=2D^2$, $x=i^2+j^2-l^2$, and $y=4i^2 j^2$. For the cosine polynomial $C_k$ of the article one has
\[
 U_k=T^k C_k,\quad U_0=1,\quad U_1=x,\quad U_{k+1}=2xU_k-yU_{k-1}.
\]
This representation also works when one length is zero. A dot product of the integer vectors multiplied by $U_k T^{10-k}$ has the common scale
\[
 Z=(Ph^5)^2T^{10}=1024h^{30}P^2 16^{20}.
\]

Use $(2i^2)^k$ in place of $U_k$ for the diagonal $A$. The denominator $10^9 h$ of the linear interpolation of $q$ divides $Z$. The checker forms the complete sum of the three orientations and the three radial contributions in units of $1/(84Z)$. All these operations use integers of unrestricted size. In particular no cosine evaluation or division with rounding is used at a vertex.

## Bounds inside one cell

In this section use coordinates $x,y,z$ equal to **sixteen times** the three lengths. Put $p=xy$, $L=(x^2+y^2-z^2)/2$, $u=L/p$ and
\[
 H_k=p^k T_k(u),
\]
where $T_k$ is the Chebyshev polynomial of the first kind. Thus $H_k=16^{2k}C_k$. The term $H_k$ is a polynomial in $L$ and $p^2$. We first differentiate in the interior with $p>0$ and use continuity at the remaining points. Use $X,Y,Z_0$ for the three upper ends in these coordinates and $R=XY$. The symbol for a unit has both ends 16. In this section $Z_0$ is a length, and $Z$ without a subscript is the common scale above.

For each frequency the checker bounds the norm of $P W_k$ and its first two derivatives in one interval by $e,f,g$, respectively. These are upper integer bounds for the largest norms of the controls, five times their first differences and twenty times their second differences. The Bernstein basis is nonnegative with sum one. Differentiating that basis gives exactly the stated difference rules. Use $E,F,G$ for the corresponding bounds in the other interval. Put
\[
 m=eE,\quad d=fE+eF,\quad b=gE+eG.
\]
For $H_k$ let $C$ bound its absolute value, $A_x,A_y$ bound its first partials, and $B$ bound the sum of individual bounds on its pure second partials.
 For a whole rectangular cell the corresponding bound for $H_k$ times the dot product of the two scaled vectors is
\[
 Cb+2(A_x fE+A_y eF)+Bm .
\]
This follows by differentiating the product twice in each coordinate. An interpolation on a clipped cell uses all ordered entries of the Hessian. Then replace $b$ by $b+2fF$, use the sum of bounds on all first partials in place of each $A_i$, and take $B$ to be the sum over all Hessian entries.

The identities $T_k(\cos t)=\cos(kt)$ and $T'_k(\cos t)=k\sin(kt)/\sin t$ give $|T_k|\le1$ and $|T'_k|\le k^2$. Indeed the quotient of sines is the sum of the $k$ exponentials with frequencies $k-1,k-3,\ldots,1-k$. Taking real parts and differentiating once more gives $|T''_k|\le k\sum_{a=0}^{k-1}(k-1-2a)^2=(k^4-k^2)/3$. The same bounds hold at the endpoints by continuity. Write $U,V$ for upper bounds on $|T'_k|,|T''_k|$. The routine `bounds` may decrease them. The identity
\[
 1-u^2=\frac{(x+y+z)(x+y-z)(x+z-y)(y+z-x)}{4x^2y^2}
\]
gives a lower bound $\rho$ by using the lower bounds of the four factors truncated at zero, dividing by $4R^2$, and capping at one. For $\rho>0$ one may take the lesser of the previous bounds and the respective upper integer roundings of
\[
 k/\sqrt{\rho},\qquad (k^2+U)/\rho.
\]
The second inequality uses $(1-u^2)T''_k=uT'_k-k^2 T_k$, obtained by differentiation. Integer square root with a comparison after squaring gives the first rounding exactly.

Here are the precise majorants of `coefficients`. Always take $C=R^k$. For $k=0$ every derivative vanishes. For $k=1$ use $H_1=L$, with first bounds $X,Y,Z_0$ and $B=3$. Their sum is at most $2(X+Y)$ on a nonempty triangle cell, using $z\le x+y$ even when $Z_0>X+Y$. In the last case the third partial is bounded by $X+Y$.

For $k\ge2$, each numerator $L_i-u p_i$ of $u_i$ has absolute value at most $z$. For instance $(x-uy)^2=z^2-y^2(1-u^2)$. Further
\[
 p u_{ij}=L_{ij}-u p_{ij}-p_i u_j-p_j u_i .
\]
Hence $|u_i|\le z/p$. The sum of the pure second derivative bounds is at most $3/p+2(x+y)z/p^2$, and the sum for all ordered pairs at most $5/p+6(x+y)z/p^2$. The bounds are sums of bounds for the individual terms. Apply these inequalities after multiplying by the indicated powers of $p$. The resulting exponents are all nonnegative, so the following are uniform over the box intersected with the triangle cone.

For the pure second derivatives use
\[
\begin{aligned}
 A_x&=R^{k-1}(kY+UZ_0),&
 A_y&=R^{k-1}(kX+UZ_0),\\
 B&=R^{k-2}\bigl(k(k-1)(X^2+Y^2)
    +U[3R+2(k+1)(X+Y)Z_0]+3VZ_0^2\bigr).
\end{aligned}
\]
The factor paired with $fE$ is $kY$ in the first term. The factor paired with $eF$ is $kX$. This follows from $p_x=y$ and $p_y=x$.

For the whole Hessian take the first sum and second sum to be
\[
\begin{aligned}
 A_\Sigma &= R^{k-1}\bigl(k(X+Y)+3UZ_0\bigr),\\
 B &= R^{k-2}\bigl(k((k-1)(X+Y)^2+2R)
  +U[5R+6(k+1)(X+Y)Z_0]+9V Z_0^2\bigr).
\end{aligned}
\]
These follow by the product and chain rules. For the diagonal terms in $A$ the absolute second derivative of $x^{2k}\|P W_k(x/16)\|^2$ is bounded by
\[
 2k(2k-1)X^{2k-2}e^2+8kX^{2k-1}ef+
              2X^{2k}(eg+f^2).
\]
Terms with zero coefficient are omitted. An actual unit symbol is held fixed, so its diagonal derivative may be dropped. For the kernel terms the calculation may keep the extra derivatives at length one using constant control vectors.

Multiply the bounds of frequency $k$ by $16^{20-2k}$, and those from each of the three angles by a further 84. Their sum $M$ bounds the second derivatives as specified above for the score of the article scaled by $84 P^2 16^{20}$. The ordinary term $q$ is affine on each open interval. At a grid corner of length two use the near value. This can only increase the upper estimate from the far interval since $q(2)\ge0$ and the far term loses two. Ordinary lengths equal to one at endpoints of a box always use the ordinary rules. The distinct unit symbol has its own tests.

## Subdivision

On a box wholly in the triangle cone, interpolate linearly in one coordinate at a time. The one-dimensional interpolation error is bounded by the second derivative bound times $1/(8h^2)$ in the chosen coordinates. Sum those estimates using the contraction of the other interpolation operators.

The clipped boxes have all their vertices at feasible grid corners. In grid coordinates one active triangle equality determines the remaining free coordinate with coefficient $\pm1$. Two such equalities force a zero coordinate and equality of the others. All three force the origin. The reasoning also applies with one side fixed to the integer $D$. Thus the intersection is the convex hull of these grid corners. To see this directly, a point not at a vertex lies on a segment in the smallest face containing it, with both endpoints in lower dimensional faces. Iterate this at most three times. For a convex representation of the point, view a corner sampled with those weights as a random vector with displacement $\delta$ from the point. Then $\mathbb E \delta_i=0$ and $\mathbb E\delta_i^2\le1/(4h^2)$ by the length of its interval. By Cauchy–Schwarz each $\mathbb E|\delta_i\delta_j|$ has the same upper bound. Taylor's inequality with the fixed entrywise bounds gives an error at most $M/(8h^2)$ also in this case. Consequently in the checker units $84Z$ the allowance is $128h^{28} M$.

An ordinary box can be permuted into increasing order of its lower indices $i\le j\le k$. It is empty of triangles if $i+j+2<k$ and whole if $i+j\ge k+1$. For the unit case order the two ordinary lower indices $i\le j$. Feasibility requires $j-i\le D+1$ and $i+j+2\ge D$. The whole box is feasible if $i+j\ge D$ and $j+1\le i+D$. The checker uses these whole-box conditions only in the forward direction. Every unresolved box is bisected in each free coordinate. Ordering the children discards only permutations within a group of equal parent indices. The printed columns are the case, $D$, number tested, number requiring subdivision, and a lower bound in billionths on the smallest negative of the feasible corner scores. A successful check has no unresolved box at the final mesh.

## The two diagonals

On the $D=8192$ grid let $u=q+h_{\rm pair}$ and $v=q+2h_{\rm pair}$, where $h_{\rm pair}$ denotes the article's function $h$. The array `e` bounds the interpolation error in $h_{\rm pair}$ on ordinary intervals with two unit sides. The checks of $u$ use this allowance at both ends. The checks of $v$ use twice the allowance. All these computations retain the scale $84Z$.

For length numerators $x=i+\alpha$, $y=j+\gamma$ with $x^2+y^2=4D^2$ and $0\le\alpha,\gamma\le1$, write $d=v_{j+1}-v_j$, $r=2j+1$. The expressions
\[
   v_p+v_j+d(4D^2-p^2-j^2)/r,\qquad p=i,i+1,
\]
interpolated with parameter $\alpha$, differ from the sum of the two chord values by at most $|d|/(2r)$. Indeed the difference up to sign is
$d(\alpha(1-\alpha)+\gamma(1-\gamma))/r$.
Subtract this allowance and both interpolation errors. The range of $i$ covers $x\le D\sqrt2$ and the range of $j$ follows by outward integer square roots on that interval. A shared endpoint can use either interval. When $x$ is the distinguished unit, use its exact separate value with $h_{\rm pair}(*)=1-D(*,*,*)/3$ in the notation of the article. Only the term $\gamma(1-\gamma)$ remains. The variable `ast` clears denominators by $12r$ for this test. The lines `Single` and `Paired` report the mesh or number of interval pairs, followed by lower bounds in billionths on the corresponding margins. The last entry on `Paired` is the distinguished case.

The routine `margins` evaluates both diameter cases and the crossing comparison at $m=5n+38$, including its monotonicity on $79\le n\le86$. The comparison at $(86,467)$ reverses sign.
 The checker separately corrupts an entry of $q$ after the initial digest check and requires a rejection for its sign. Exact integer arithmetic, parsing, the unmodified program and the quoted interpreter are part of the computational trust boundary. The separate [implementation using arrays](ready/verify87.py) checks the same witness with a different error analysis. Their subdivision counts need not agree.
