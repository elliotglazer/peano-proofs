# TG-E04. Testing the need for the second companion

The construction in [the refinement](twelve.md) tests the horizontal coordinate of the nearer even companion. One cannot just keep the nearer vector and infer the revised conductor bound from its length. In fact with the prescribed odd cutoff $1.65$ and horizontal bound $q^2\le12N$, one cannot lower the even cutoff to $5.18$ within the two classes of approximants.

Take $N=2^{28}+1$, $T=N/2$, $\alpha=9129/56756$. In the normalized lattice let
\[
 k=12027,\quad u=16351,\quad a=3869,\quad c=5260,\quad m=k+u=28378.
\]
For $b=\pi$ or $b=3.142$ use the vectors
\[
 v=(k/\sqrt T,b\sqrt T(2k\alpha-a)),\qquad
 w=(u/\sqrt T,b\sqrt T(2u\alpha-c)).
\]
We have $kc-ua=1$, $2k\alpha-a=1/m$ and $2u\alpha-c=-1/m$. Thus these two vectors are a basis. Write $s=|v|^2$ for the actual squared length in this scaling. Direct rational bounds from $3.14159<\pi<3.14160$ give
\[
      1.65^2<s<2.724,\qquad
      -s/2<\langle v,w\rangle<0,\qquad
      b^2/s>1.65^2,\qquad 4b^2/s>14.
\]
Every nonzero integer multiple of $v$ has norm greater than $1.65$. Every other vector has orthogonal projection off the line of $v$ of norm at least $b/\sqrt s$. This excludes every odd approximation of length at most $1.65$, including the shifted ones. It also proves that the sample is minor since a major center would have $X\le400<1.65\sqrt T$.

For the even branch the tested length in units $\sqrt T$ is twice the norm of an even vector. A primitive even vector cannot be a multiple of $v$, whose first coordinate before scaling is odd. An absolute coefficient of $w$ at least two already gives squared norm above 14. For coefficient one after an overall sign, the vector has the form $w+jv$ with $j$ odd. At $|j|\ge3$ its projection onto the span of $v$ has norm at least $2.5\sqrt s$. For $j=1$ we have the nearer companion, with reduced denominator $q=2m=56756$. But $m^2>6T$ so $q^2>12N$. For $j=-1$ the denominator is $2(u-k)=8648$ and the normalized length satisfies
\[
      5.184 < 2\sqrt{(u-k)^2/T+4b^2T/m^2}< 5.185 .
\]
The opposite companion therefore supplies the approximation with the desired horizontal bound, and the stated $5.18$ alternative fails at this sample. This concerns the method of choosing approximants. A bound for $d$ by some means other than $d\mid q$ could behave differently.

The [test](test.py) checks the rational inequalities and all major-center separations. In checking the end cases $b=3.14159,3.14160,3.142$, all quantities to be compared can be written as affine functions of $b^2$ or their ratios with positive denominator. The earlier attempt to certify the minor property using only $1/(56756\cdot430)>24/T$ failed. That crude inequality is false. The projection proof above avoids it. The direct finite alternative checks $|2q\alpha-\operatorname{round}(2q\alpha)|>2q\cdot24/T$ at every odd $q\le215$.

