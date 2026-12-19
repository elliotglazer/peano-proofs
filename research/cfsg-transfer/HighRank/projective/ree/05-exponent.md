# A bounded polynomial elimination for the Ree exponent

**Theorem R5.** Let \(K=\mathbf F_{3^f}\), with \(f\ge3\) odd, and let \(\sigma=3^j\), \(0<j<f,\ (j,f)=1,\ (\sigma+2,3^f-1)=1\). Let \(e\) be the even residue modulo \(3^f-1\) with \(e(\sigma+1)\equiv2\). If [R4 (T)](04-thompson.md) holds for every pair specified there, then
\[
                        2j\equiv1\pmod f .
\]
Thus \(j=(f+1)/2\) and the square of \(\sigma\) on \(K\) is cubing.

The starting idea of eliminating the three unknown powers by four successive equations is from the argument of Bombieri as presented in [Enguehard, §7 (1)(a), pp. 111–113](https://www.numdam.org/item/AST_1986__142-143__49_0.pdf#page=64). Here the elimination uses two quadratics and a shift of four indices. We give new degree bounds and finite tests, with no appeal to a classification over infinite fields or to an external list of exceptions. The two small computations are specified in §§5–6 and replayed by [exponent.py](exponent.py) using [witnesses.json](witnesses.json).

## 1. Four equations

Write \(q=3^f\). Given \(z\in K\), choose the unique \(y\) with \(y^{\sigma+2}=1+z^{\sigma+2}\), and write \(u=z^{\sigma+1}-y^{\sigma+1}\). For \(z\ne-1\), \(y\ne0\). Denote iterates under \(\sigma\) by subscripts, starting at zero. Then
\[
 C_i=1+z_i^2 z_{i+1},\qquad y_{i+1}=C_i/y_i^2,\qquad
 u_i=z_i z_{i+1}-C_i/y_i .
\]
We construct a polynomial \(P\in\mathbf F_3[Z_0,Z_1,Z_2,Z_3,Y]\) of total degree at most \(D=507\) satisfying
\[
          P(z_0,z_1,z_2,z_3,y)=0\qquad(z\ne-1).                   \tag{1}
\]
Nonvanishing of this formal polynomial follows from any one successful specialization in §5.

In the formal calculation take \(C_i=1+Z_i^2 Z_{i+1}\), \(A_0=Y,\ B_0=1\), and
\[
 A_{i+1}=C_i B_i^2,\quad B_{i+1}=A_i^2,\quad
 N_i=Z_i Z_{i+1}A_i-C_i B_i\qquad(0\le i<3).
\]
Then \(y_i=A_i/B_i,\ u_i=N_i/A_i\) after substitution. Form the row
\[
 H_i=(Z_iB_i,\ A_i-(Z_i+1)B_i,\ -A_i,\ B_i)\qquad (0\le i\le3).
\]
At the given point it is orthogonal to the column
\[
 D_i=\big((u_i-1)^e,\ u_i^e,\ (u_i+1)^e,\ (u_i^2-1)^e\big)^{\rm T}
\]
by (T). Temporarily suppose \(u\notin\mathbf F_3\). Then \(D_i\) is entrywise nonzero. The congruence on \(e\) gives \(D_{i+1}\) proportional to \(V_i/D_i\), with entrywise operations, where
\[
\begin{aligned}
 (p_i,q_i,s_i,t_i)&=\big((N_i-A_i)^2,N_i^2,(N_i+A_i)^2,A_i^2\big),\\
 V_i&=(p_it_i,q_it_i,s_it_i,p_i s_i),\\
 R_i&=(q_is_i,p_is_i,p_iq_i,q_it_i).
\end{aligned}
\]
Thus \(V_i R_i\) has all entries equal. In particular the two-row arrays
\[
 E=\begin{pmatrix} H_1\\ H_3 V_2 R_1\end{pmatrix},\qquad
 O=\begin{pmatrix} H_0 V_0\\ H_2 V_1\end{pmatrix}                 \tag{2}
\]
annihilate \(D_1\) and its entrywise reciprocal respectively. The row products in (2) are entrywise.

Index the four columns by \(0,1,2,3\). Let \(E_{ab}\), \(O_{ab}\) denote the respective two-column determinants. Write \(D_1=(d_0,d_1,d_2,d_3)^{\rm T}\). From \(ED_1=0\) we have
\[
 E_{01}d_0=E_{12}d_2+E_{13}d_3,\qquad
 E_{01}d_1=-E_{02}d_2-E_{03}d_3.
\]
The reciprocal equations have identical signs. Multiply the matching identities to obtain two quadratics with a common root \(d_2/d_3\):
\[
    (E_{i2}w+E_{i3})(O_{i2}+O_{i3}w)-E_{01}O_{01}w,\qquad i=0,1 .
\]
No assumption that a minor is nonzero enters. For coefficients \((a,b,c),(d,h,k)\) in descending order their resultant is
\[
                    F=(ak-cd)^2-(ah-bd)(bk-ch).
\]
This formula still vanishes with a common root when a leading coefficient is zero. Finally set
\[
             P=F\prod_{i=0}^2 N_i(N_i-A_i)(N_i+A_i).
\]
This gives (1) also at \(u\in\mathbf F_3\). The row degrees of \(H_i\) are bounded by \(1,3,7,15\), those of \(N_i\) by \(3,5,9\), and those of \(V_i,R_i\) by \(12,20,36\). The minors of \(E,O\) therefore have degrees at most \(74,40\). The quadratics have coefficient degrees at most \(114\), \(F\) has degree at most \(456\), and the final product adds at most \(51\).

## 2. Eliminating the last input

Divide \(P\) by the highest power of \(Y\) common to its terms, obtaining \(P_0\) with nonzero constant coefficient in \(Y\). This preserves (1). Let \(d=\deg_Y P_0\). Introduce four new indeterminates \(Z_4,\ldots,Z_7\). At the points of (1) we have
\[
                 y_4=\frac{C_3 C_1^4}{C_2^2 C_0^8} y^{16}.
\]
Write \(D_0^*=C_2^2 C_0^8\) and form
\[
       P_4=(D_0^*)^d P_0\!\left(Z_4,Z_5,Z_6,Z_7,
                      \frac{C_3 C_1^4}{D_0^*} Y^{16}\right).
\]
This polynomial has degree at most \(31D\) in the \(Z\)-variables and \(16d\) in \(Y\). For \(d>0\) take the Sylvester determinant in \(Y\) for \(P_0,P_4\), of sizes \(d,16d\). It is nonzero. Indeed specialize \(Z_4=-1/Z_3^2\), so \(C_3=0\) and \(P_4\) becomes a nonzero constant in \(Y\). Its nonvanishing follows because substitution of \(-1/Z_3^2\) into a polynomial in \(Z_4,Z_5,Z_6,Z_7\) preserves distinct powers. The leading coefficient of \(P_0\) is unchanged, so the specialized determinant is nonzero by triangularity. This is a polynomial test after clearing a power of \(Z_3\).

The determinant vanishes on all \(z\ne-1\) since specialization then supplies the common root \(y\), including at any degree drop. Its degree is at most \(16D^2+31D^2\). When \(d=0\) simply use \(P_0\). Multiply the result by \(Z_0+1\). In either case we get a nonzero polynomial on eight indeterminates of total degree at most
\[
                         47\cdot507^2+1 <3^{15}
\]
vanishing at \((z,z^\sigma,\ldots,z^{\sigma^7})\) for every \(z\in K\).

We use a digit observation also below. If a nonzero polynomial in \(m\) variables of degree less than \(3^b\) vanishes under the first \(m\) successive powers of \(\sigma\) on all of \(K\), and \(f\ge b\), then two residues \(0,j,\ldots,(m-1)j\bmod f\) coincide or have cyclic distance less than \(b\). Otherwise the blocks of \(b\) ternary digits starting at these residues are disjoint, including the block beginning at zero. Replacing the powers by their reduced Frobenius exponents therefore preserves distinct monomials and has degree at most \(3^f-1\), contradicting the root bound. The same argument covers a single variable.

If \(f>7\) all eight residues are distinct. Thus there is a relation
\[
       \ell j\equiv \delta A\pmod f,\qquad
       1\le\ell\le7,\quad 1\le A\le14,\quad \delta=\pm1.           \tag{3}
\]
For \(7<f<15\) the relation already follows from \(\ell=1\).

## 3. Contracting a relation

Exclude the desired case \((\ell,A,\delta)=(2,1,+1)\). We may discard \(\ell=2\) with even \(A\) because \(f\) is odd and the relation with \(\ell=1\) is then available. There are 181 triples left. For **each** such relation we will have another nonzero polynomial on just \(\ell\) variables.

Set \(c=3^A,\ m=\max(3,\ell),\ \lambda=\lfloor m/\ell\rfloor\). In the construction of \(P\) and of \(C_0,\ldots,C_{\ell-1}\) substitute
\[
 Z_i=W_{i\bmod\ell}^{\,c^{a_i}}\quad(0\le i\le m),\qquad
 a_i=\begin{cases}
 \lfloor i/\ell\rfloor &\delta=+1,\\
 \lambda-\lfloor i/\ell\rfloor &\delta=-1.
 \end{cases}                                                      \tag{4}
\]
Under (3) these are the actual successive \(z_i\) when the \(W\)-variables are \((w,w^\sigma,\ldots,w^{\sigma^{\ell-1}})\), with \(z=w\) in the plus case and \(z=w^{c^\lambda}\) in the minus case. In either case \(w\) ranges over \(K\).

Compute \(R_0^*=1,\ R_{i+1}^*=C_i/(R_i^*)^2\) as formal fractions, and let \(R=R_\ell^*\). Thus \(y_\ell=R y^{(-2)^\ell}\). By (3) the following binomial in \(Y\), after clearing monomial inverses and denominators, has \(y\) as a root for \(z\ne-1\):
\[
 \begin{cases}
     Y^{c-(-2)^\ell}=R &\delta=+1,\\
     Y^{1-c(-2)^\ell}=R^c &\delta=-1.
 \end{cases}                                                      \tag{5}
\]
These exponents are nonzero. If negative, negate the exponent and invert the right side. Both coefficients are nonzero whenever all \(C_i\) are nonzero.

Take the resultant of the substituted \(P\) and this binomial in \(Y\), padding \(P\) to degree \(D\) if desired. Its nonvanishing is proved by the 181 small specializations in §5. Since the binomial retains its degree at those specializations, a degree drop in \(P\) has no effect on nonvanishing. For example one can triangularly eliminate the extra rows of a padded Sylvester determinant with the nonzero leading binomial coefficient.

The substituted \(P\) has \(W\)-degree at most \(D c^\lambda\). The numerator and denominator degrees of \(R\) are at most \(3(2^\ell-1)c^\lambda\) by the recurrence. The binomial therefore has coefficient degrees at most \(3(2^\ell-1)c^{\lambda+1}\) and \(Y\)-degree at most \(2^\ell c+1\). Thus after multiplying the resultant by \(W_0+1\) we have a nonzero relation on the first \(\ell\) iterates, valid even at \(z=-1\), of degree less than
\[
                       B=D\,2^{\ell+2}\,3^{A(\lambda+1)}+2 .        \tag{6}
\]
Let \(b\) be the least integer with \(3^b>B\). By the digit observation, if \(f\ge b\) and \(f>7\), some \(1\le m'<\ell\) satisfies
\[
                 m'j\equiv\delta' B'\pmod f,\qquad 1\le B'<b
                                                                    \tag{7}
\]
for a sign \(\delta'\). For \(\ell=1\) this is impossible.

## 4. Bounding the remaining checks

If \(f>7\), choose (3) with \(\ell\) minimal. For \(\ell\ge2\) we have \(b\le40\), and for \(\ell=1\) we have \(b\le64\). If (7) applies, the integer \(\ell\delta' B'-m'\delta A\) is divisible by \(f\) and nonzero. Equality to zero would give \(B'<A\le14\), contradicting minimality. Thus every failure has
\[
                         f\le7\cdot39+6\cdot14=357 .
\]

It suffices to test possible **least** failures. The hypotheses pass to every subfield of degree \(d>1\) dividing \(f\): take the Frobenius indices modulo \(d\) and the exponent modulo \(3^d-1\). The restriction of \(e\) is still even and satisfies its defining congruence. It is not zero modulo \(3^d-1\). Hence \(2j\equiv1\pmod d\) on every proper such subfield in a least failure. Taking the prime-power factors of \(f\) shows \(f=p^r\) for a prime \(p\), and \(2j\equiv1\bmod (f/p)\). This also applies when \(f=p\).

The remaining test loops over odd prime powers \(3\le f\le357\) and \(1\le j<f\). Retain only
\[
  (j,f)=1,\qquad (3^j+2,3^f-1)=1,\qquad f/p\mid 2j-1,\qquad f\nmid 2j-1.
\]
For \(f>7\) require some (3) among the retained triples, and apply the necessary digit test to every such relation with \(A\) the least cyclic distance from \(\ell j\) to zero. The initial test uses only these nearest distances, so there is no assumption of uniqueness of the signs in the definition of the 181 formal triples. We may keep all the cases at \(f\le7\). This leaves 1,153 pairs with largest degree 337. Section 6 excludes them all, proving R5.

## 5. Replay of nonvanishing

The first array of [witnesses.json](witnesses.json) supplies one row \((k,\ell,A,\delta,\mathbf w)\) per required triple. Evaluate (4) in a field of \(3^k\) elements using the entries of \(\mathbf w\) as the \(W_i\). Represent polynomials in the field generator by packing their coefficient digits in base three, lowest degree first. Use the relation \(x^k=n(x)\), with \(n\) packed as \(5,4,5,4,11\) respectively for \(k=3,4,5,6,7\). The replay verifies that the powers of \(x\) give all nonzero residues without repetition, proving these are fields and providing the multiplication tables.

The check demands nonzero \(C_i\), then computes the binomial of (5) in the form \(Y^\nu-b\). It constructs the two quadratics in §1 with univariate polynomial coefficients in \(Y\), evaluates \(F\), and tests
\[
           \gcd(Y^\nu-b,F)=1,\qquad
           \gcd(Y^\nu-b,(N_i+\epsilon A_i)^2)=1
                 \quad (0\le i\le2,\ \epsilon=0,1,-1).
\]
The squares introduce exactly the same roots. Each power \(Y^\nu\) can be reduced modulo the indicated polynomial by repeated squaring. These are the complete conditions for the nonvanishing used in §3. They also give \(P\ne0\) as needed in §2, since a zero polynomial would specialize to zero. The test does not require any small field to satisfy the actual input hypotheses of R5.

## 6. Replay of the final field tests

For each surviving \(f\), the other array supplies a monic modulus
\[
                      p_f=x^f-\sum_i d_i x^i
\]
by listing the nonzero \(d_i\). The checker verifies \(x^{3^f}=x\bmod p_f\) by \(f\) cubings. Thus \(p_f\) divides the separable polynomial \(x^{3^f}-x\) having as its roots precisely \(\mathbf F_{3^f}\). Even irreducibility of the modulus is unnecessary.

In that quotient put \(z=x,\ y=(1+x^{\sigma+2})^h\) where \(h\) is the least positive inverse of \(\sigma+2\) modulo \(3^f-1\). At every root of \(p_f\) this gives the required \(y\), including when the base vanishes. Take \(u=z^{\sigma+1}-y^{\sigma+1}\), compute the three powers \((u-1)^e,u^e,(u+1)^e\), and evaluate the left side of (T). Its residue is nonzero in every case. Therefore the identity fails at some root of \(p_f\) in the required field.

Run the following in this directory, with Python 3.10 or later and NumPy.

~~~text
python -B -X utf8 exponent.py
~~~

Compare with [exponent.txt](exponent.txt). The specialization arithmetic uses digit and integer operations only. In the last tests NumPy performs integer convolutions of two vectors of length at most 357 with entries in \(0,1,2\), so the coefficients are at most \(1428\). During reduction the high tail is reduced modulo three before replacing \(x^f\), adding at most \(5\cdot4\) in each pass, with at most four passes even for a cubed input since each replacement drops degree by at least \(f/2\). All arithmetic therefore fits signed 32-bit entries. Checks include a repeated-factor modulus, an invalid specialization, a missing witness set and the actual target exponents to test that they are not excluded.

## 7. Arithmetic scope

All polynomial bounds above are absolute. The Sylvester determinant here is the coefficient matrix for \(aP+bQ\) with \(\deg a<\deg Q,\ \deg b<\deg P\), using the declared degrees. A common root forces a nontrivial evaluation functional annihilating the image. Conversely for the nonvanishing checks in §5, coprimality and full binomial degree imply trivial kernel by division. Thus no elimination theorem over an infinite field is needed. The nonvanishing in §2 is a substitution in finite polynomials, clearing \(Z_3\) powers. Determinants, multiplication, digit comparisons and the two bounded lists are finite arithmetic. In particular the fixed computations are not a search through a conjectural bound on possible group orders. The bounds on the field degrees of least failures follow from (1)–(7).
