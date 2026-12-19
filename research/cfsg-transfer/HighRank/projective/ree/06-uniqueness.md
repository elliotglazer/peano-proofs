# Recovering the action from the exponent

**Theorem R6.** With the hypotheses of [R1](01-action.md), any two groups for the same \(q\) are isomorphic.

The comparison is [Enguehard, §8, pp. 129–133](https://www.numdam.org/item/AST_1986__142-143__49_0.pdf#page=82). We compare two possible point permutations directly. In particular the first-coordinate argument below does not use a published formula for the coefficient of the unknown parameter, or assume that the parameter in a given realization is zero.

## 1. Comparing the two actions

By [R3](03-law.md), [R4](04-thompson.md) and [R5](05-exponent.md), both groups act faithfully on the same set
\[
                           \Omega=U\cup\{\infty\}
\]
with the same left translations, same scalar action and same multiplication in \(U\). The Frobenius exponent is \(\sigma=3^{(f+1)/2}\). We use the normalizations of R4 in both groups and distinguish the second by a tilde. Thus
\[
 e=\sigma-1,\qquad e(\sigma+2)\equiv\sigma+1\pmod{q-1},
 \qquad \eta=(b,0,1),\quad\widetilde\eta=(\widetilde b,0,1).
\]
Here \(\sigma^2\equiv3\bmod q-1\). It remains to show equality of the permutations \(s,\widetilde s\). These agree on \(\Omega_0=X\cup\{\infty\}\) by R4 §3, including the interchange of \(\infty\) and \(0\).

Write \(f(x)=(a(x),b_1(x),\Gamma(x))\) as in R4 §3. The third coordinate already agrees by R4 (3). Write \(B(x)=\widetilde b_1(x)-b_1(x)\). In
\[
 f(x)=\eta^2\,{}^{-1} f(\zeta(x)),\qquad
 g(x)={}^{(x-1)^{-e}}g(\zeta(x)) Y(-1/(x-1))
\]
from R4 (2), the left superscript \(-1\) means the action of \(t\), and \(\zeta(x)=(x+1)/(x-1)\). Since \(g(x)={}^{-1}(f(-x)^{-1})\), its second-coordinate difference is \(-B(-x)\). All mixed terms in the second coordinate depend only on third coordinates. Hence
\[
             B(x)=B(\zeta(x)),\qquad
             (x-1)^2 B(-x)=B(-\zeta(x)).
\]
For \(x\ne0,\pm1\) use \(-\zeta(x)=\zeta(1/x)\), then replace \(x\) by \(-1/x\). This gives
\[
              \big((x-1)^2(1+1/x)^2-1\big)B(-x)=0.
\]
The factor cannot vanish by the nonsquare discriminant in R4 §3. At \(1,0,-1\) the second coordinates agree by the first two lines of R4 (1) and \(g(1)=m(1)\). Thus \(B=0\).

Set \(d=\widetilde b-b,\ L(x)=\widetilde a(x)-a(x)\). The first-coordinate difference of \(g(x)\) is \(L(-x)\), since inversion and \(t\) both negate the first coordinate up to terms already equal. Also \(\eta^2=(1-b,0,-1)\). The very same two formulas now give
\[
           L(x)+L(\zeta(x))=-d,\qquad
           (x-1)^{\sigma+1} L(-x)=L(-\zeta(x)).
\]
Exactly the two linear equations of R4 §3, with exponent \(\sigma+1\) and constant \(d\), give
\[
       L(x)=d\frac{x^{\sigma+1}-(x-1)^{\sigma+1}}
                      {(x^2-1)^{\sigma+1}-x^{\sigma+1}}.          \tag{1}
\]
Indeed \((\sigma+1,q-1)=2\), so the denominator argument is unchanged. At \(x=1,0,-1\) the differences are respectively \(-d,-d,0\) by R4 (1) and \(g(1)=m(1)\), giving (1) there too.

## 2. Removing the remaining constant

Suppose \(d\ne0\). Take the first-coordinate difference in R4 (4) for \(yz\ne0\), with \(y^{\sigma+2}-z^{\sigma+2}=1,\ u=z^{\sigma+1}-y^{\sigma+1}\). It gives
\[
                  y^{\sigma+2} L(-u)=-d+z^{\sigma+2} L(u).
\]
On substituting (1), cancelling \(d\), and putting \(V=1+z^{\sigma+2}\), we obtain
\[
       (V-1)(u-1)^{\sigma+1}-V(u+1)^{\sigma+1}
                           +(u^2-1)^{\sigma+1}=0.                 \tag{2}
\]
The coefficient of \(u^{\sigma+1}\) has cancelled by the defining equation of \(y,z\). This must hold for every \(z\ne0,-1\).

Since \((2-\sigma)(2+\sigma)\equiv1\), we have \(y=V^{2-\sigma}\) and
\[
 u=z^{\sigma+1}-V^{\sigma-1}=(z^{\sigma+1}-1)/V .
\]
Use indeterminates \(w,z\) to stand for \(z^\sigma,z\), and abbreviate
\[
 V=1+wz^2,\quad T_*=1+w^2 z^3,\quad N=wz-1,\quad N_*=w z^3-1,
 \qquad A_\pm=N\pm V,\quad B_\pm=N_*\pm T_* .
\]
Clearing the denominators in (2) gives
\[
 (V-1)A_- B_- V T_*-V A_+ B_+ V T_*+A_- B_- A_+ B_+=0.          \tag{3}
\]
The coefficient of \(wz^2\) is one, since \(A_+,B_+\) are divisible by \(w\), and \(A_-,B_-\) have constant term one. The degrees in \(w,z\) are at most \(8,12\). For \(q\ge243\), the exponents after \(w=z^\sigma\) are still distinct, since \(\sigma\ge27\), and the degree is at most \(8\sigma+12<q-2\). This contradicts (3) on \(q-2\) points.

For \(q=27\), take \(z^3=z+1\) using the cubic without a prime-field root. Then \(\sigma=9,\ y=-z^2+z,\ u=z^2+z+1\). The values of \((u-1)^{10},(u+1)^{10}\) are \(z,u\) respectively, and the left side of (2) is \(z^2+1\ne0\). Thus \(d=0\) in every case, proving equality of \(f,\widetilde f\), of \(g,\widetilde g\), and of \(\eta,\widetilde\eta\).

## 3. The first two orbits

Let \(H=C_G(t)\), \(A=M-X\). Here the letters for the actual subgroups are common to the two actions at infinity, and the point \(0\) is the identity of \(U\). On \(A\) the two actions of \(s\) agree because the first coordinate can be scaled to one, using regularity on \(Z^\#\), and \(s\) inverts \(T\). The group \(XT\) is transitive on \(A\). In \(H\) the two double cosets of \(XT\) are \(XT\) and \(XT s X\), by the projective action on \(\Omega_0\). Consequently the orbit of \(A\) is
\[
                           \Omega_1=A\ \cup\ X s(A).
\]
This set is common to the two actions, as is \(s\) on it. Indeed on \(Y(c)s(a)\) for \(a\in A,\ c\ne0\), use
\[
             sY(c)s=Y(-1/c)s[c^e]Y(-1/c)
\]
and the invariance of \(A\) under \(XT\). The case \(c=0\) uses \(s^2=1\).

Every stabilizer in \(H\) of a point off \(\Omega_0\) has order at most two. Its two-part is at most two by the point stabilizer in \(G\). A three-element fixes only one point, which would have to be fixed by \(t\). Any possible other prime of odd order divides \(q-1\) by the point stabilizer order. An element of that prime order in \(H\) is conjugate in \(H\) to a member of \(V^\#\). It fixes just the two opposite points by the free action on \(U^\#\), both on \(\Omega_0\).

The point \(\eta^5Y=Y\eta^2\) belongs to \(\Omega_1\), since \(s(m(1))=\eta^2\), and is fixed by \(s\) by R4 (1). Thus
\[
 |\Omega_1|=|H|/2=(q^3-q)/2,\qquad
 |\Omega_2|=(q^3-q)/2,\quad
 \Omega_2=\Omega-(\Omega_0\cup\Omega_1).
\]
No transitivity assumption on the unknown part of the permutation is needed.

## 4. All fixed point sets

Call the fixed point set of an involution a line. All have \(q+1\) points since \(L(t)=\Omega_0\) and the involutions are conjugate. Every two points determine precisely one line since the two-point stabilizer is cyclic of order \(q-1\). We show that the collection of lines is the same in the two actions.

The line \(L(s)\) lies in \(\Omega_1\). Its point \(\eta^5Y\) found in §3 has an orbit in \(L(s)\) under \(C_H(s)\) of size at least \(|C_H(s)|/2=q+1\), by the stabilizer estimate and the dihedral involution centralizer in \(L\). Thus all of \(L(s)\) is known.

For the other line put \(w=Y\eta=\eta^7Y\). The last product of R4 (1) gives
\[
                         ts\, w\, s=w\,s\, t\eta^6
\]
as group elements. As permutations this shows that \(ts\) fixes the point \(w\). It also fixes each point \(w g(x)^{-1}\), \(x\in K\). Indeed \(g(x)^{-1}=\omega(m(x)^{-1})\), so the displayed identity reduces the assertion to \(t\eta^6\) fixing \(m(x)^{-1}=(-1,-x,0)\). This holds by translation by \(\eta^6=(-1,0,0)\) followed by \(t\). The \(q\) new points are distinct and different from \(w\) by injectivity of \(\omega\). This determines all of \(L(ts)\).

The involutions of \(G\) lie in just three orbits under \(B\), represented by \(t,s,ts\). The first orbit consists of the \(q^2\) involutions fixing infinity. For the others a member of \(B\) centralizing one of them must fix zero as well and hence lie in \(T\); the centralizer there has order two. The two are not conjugate in \(B\), since such a conjugator would likewise be in \(T\) and would make the unique involution of \(T\) a square, whereas \(q-1\equiv2\bmod4\). The three orbit lengths add to \(q^2+|B|=q^2h=[G:H]\). Hence all lines are translates by the common \(B\) of the three determined lines.

## 5. Determining the last images

Take \(p\in\Omega_2\). There are \(q^2\) lines through it, by the unique line on two points. Each such line with at most one point in \(\Omega_0\cup\Omega_1\) uses at least \(q-1\) other points of \(\Omega_2\), disjointly. Their number is at most
\[
                     (|\Omega_2|-1)/(q-1)< q(q+1)/2.
\]
Thus there are at least two distinct lines through \(p\) on each of which at least two points have known images. The image of a line is a line by conjugation. Each of the two image lines is determined by two known images, and their unique intersection must be the image of \(p\). This proves \(s=\widetilde s\). Since \(B\) together with \(s\) generates \(G\) by double transitivity, and the coset action is faithful by simplicity, the two groups agree as permutation groups.

The count involves arrays on at most \(q^3+1\) points and \([G:H]\) lines. All exponents and powers are bounded by direct finite-field arithmetic, and the only separate field test is the cubic above. Coupled with [R7](07-model.md), this gives the odd-characteristic half-\(G_2\) catalogue conclusion.
