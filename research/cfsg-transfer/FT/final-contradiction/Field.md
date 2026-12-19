# Two prescribed norms and the final group calculation

This is a paper argument in first-order \(I\Sigma_1\). Sections 1–2 answer the [coset-count question in the plan](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/verification/public/transfer/earlier/R077/research/feit-thompson/README.md). Sections 3–6 prove the implication used in [AppendixCPrimeComparison, lines 44–67](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder/AppendixCPrimeComparison.lean#L44-L67), using the coordinates from [the earlier B1 proof, §5](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/paired-field.md). The only inputs are elementary group and finite-field arithmetic. In particular the group calculation makes no use of a character estimate.

## 1. The exact second moment

Let \(K\) be any finite field of size \(M\), let \(D\le K^\times\) have order \(m\), and set \(r=(M-1)/m\). Number the cosets \(D_i\) in any order. Define
\[
 c_{ij}=\#\{x\in D_i:1-x\in D_j\}.
\]
Then
\[
 \sum c_{ij}=M-2,\qquad
 \sum c_{ij}(c_{ij}-1)=(m-1)(m-2).
\]
For the second equality take distinct \(x,y\) in the same cell. The map
\[
 (x,y)\longmapsto (a,b)=(x/y,(1-x)/(1-y))
\]
lands in the ordered pairs of distinct elements of \(D\setminus\{1\}\). Indeed \(a=b\) forces \(x=y\). Conversely
\(y=(1-b)/(a-b)\), \(x=ay\), \(1-x=b(1-y)\) give the inverse. Both \(y\) and \(1-y\) are nonzero since \(a,b\ne1\), and then the same holds for \(x,1-x\). This handles \(m=1,2\) as well.

The center of the estimate required by the source is \(m^2/M\). Expanding about this particular number gives the integer identity
\[
 \sum_{i,j}(Mc_{ij}-m^2)^2
   = M^3-3mM^2+2m^2M+m^2 < M^2(M-m).                       \tag{1}
\]
Here \(\sum c_{ij}^2=M+m^2-3m\) and \(r^2m^2=(M-1)^2\). The strict inequality uses \(m(2M+1)\le(M-1)(2M+1)<2M^2\).

For any \(t\in K^\times\), the number of ordered solutions of \(a+b=t\) in \(D_i\times D_j\) is one cell of this array, by dividing by \(t\). In particular for odd characteristic the number \(N\) of \(a\in D\) with \(2-a\in D\) satisfies
\[
                    (MN-m^2)^2 < M^2(M-m) < M^3.              \tag{2}
\]
This gives the squared estimate in [NormPointCharacterBound, lines 65–115](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder/NormPointCharacterBound.lean#L65-L115). For the affine action the conjugates of the translation by 1 are precisely the translations by members of \(D\), and their products add the translation parameters. Thus the count is also the affine square-pair count in that reference. There is no coprimality assumption on \(m\) here. When \(t=0\) division by \(t\) fails and the solution count is \(m\) or zero according as \(D_j=-D_i\) or otherwise.

## 2. Which norm pairs follow

Take \(M=p^q\) for an odd prime \(p\), \(q\ge3\), and \(m=1+p+\cdots+p^{q-1}\). Then \(D=\{a:a^m=1\}\) has order \(m\) and is the kernel of the surjective norm \(K^\times\to\mathbb F_p^\times,\ a\mapsto a^m\). Indeed \(K^\times\) is cyclic, the image has size \(p-1\), and each value is fixed under \(p\)-th powering. The cosets are exactly the fibers of the nonzero norm values. Multiplying factors \(a,a^p,\ldots,a^{p^{q-1}}\) computes the norm on the finite field. Equivalently the Frobenius orbit of \(a\) gives its minimal polynomial by the root bound and invariance of the orbit product. If its length is \(d\mid q\), the multiplication matrix on \(K\) is the sum of \(q/d\) diagonal blocks on copies of \(\mathbb F_p[a]\). Each has determinant the product of the conjugates.

For \(q\ge5\), **every cell has more than one point**. If a cell had size at most 1, then
\[
  m^2/M-c_{ij}> p^{q-2}-1 > \tfrac23 p^{q-2},
  \qquad \tfrac49 p^{2q-4}\ge\tfrac43 M.
\]
This contradicts (1). The proof uses \(p\ge3\), \(p^{q-2}\ge27\) and \(p^{q-4}\ge3\).

For \(q=3\) the inequality (2) by itself is insufficient. For instance when \(p=5\), \(M=125,\ m=31\), the value \(N=1\) satisfies even (2). Here is an independent argument giving **at least six points in every cell**. Fix the two nonzero required norms \(A,B\) of \(x,1-x\). There are \(p\) monic cubics \(f\) over \(\mathbb F_p\) with \(f(0)=-A,\ f(1)=B\), obtained by adding \(\gamma X(X-1)\) to one solution. Neither 0 nor 1 is a root and each of the other \(p-2\) elements excludes only one parameter. At least two cubics have no root and are irreducible. For each, the residue class of \(X\) in its field of \(p^3\) elements satisfies \(X^{p^3}=X\), so the cubic divides \(X^{p^3}-X\). The latter splits into distinct linear factors in \(K\), by the group order of \(K^\times\). Each cubic therefore contributes three distinct roots \(x,x^p,x^{p^2}\) disjoint from the roots of the other cubic. Evaluation at 0 and 1 gives exactly the prescribed norms. This also proves the special case of [CubicNormOnePoint](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder/CubicNormOnePoint.lean) after the change \(a=2x\).

Thus for the odd prime degree \(q\) used in [DoubleNormNontrivialPoint](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder/DoubleNormNontrivialPoint.lean#L21-L63) there exists \(a\ne1\) with \(a,2-a\in D\). This conclusion does not use \(q<p\) or \(\gcd(m,p-1)=1\). Those hypotheses enter later. The omitted quadratic case is genuinely different. In degree two the equations \(N(a)=N(2-a)=1\) give \(a+a^p=2\), hence \(a=a^p=1\). In the source a contrary pair with \(q=2<p\) violates coprimality since \(m=p+1\) and \(p\) is odd.

## 3. The precise group implication

Let \(p,q\) now be primes and \(m=(p^q-1)/(p-1)\) with \(\gcd(m,p-1)=1\). Suppose a finite group contains copies \(P(z)\) of \((K,+)\), \(|K|=p^q\), and \(U\) of the above \(D\), with
\[
                  a^{-1}P(z)a=P(za) \qquad (a\in U=D).
\]
Let \(s=P(1)\) normalize an abelian \(p'\)-subgroup \(Q\). Suppose \(t=y^{-1}sy\) normalizes \(U\) for some \(y\in Q\). Then \(p\le q\).

Suppose to the contrary \(q<p\). As observed in §2 this forces \(q\ge3\) and \(p\ge5\). Put \(H=PU\) and \(Y=Q\langle s\rangle\), using \(X^v=v^{-1}Xv\). Both products are semidirect by orders. Coprimality gives
\[
                 K^\times=\mathbb F_p^\times D,\qquad
                 \mathbb F_p^\times\cap D=1 .
\]
Every subgroup of \(H\) properly containing \(U\) contains a nonzero translation, hence all translations by conjugating and powering. For every \(i\) prime to \(p\),
\[
                   U\cap U^{s^i}=1,\qquad H\cap H^{t^i}=U.       \tag{3}
\]
For the first assertion an element of the intersection centralizes the translation \(s^i\), by the commutator in \(P\cap U\). This forces scalar 1. If the second intersection is larger it equals \(H\), so \(t^i\) and \(t\) normalize \(H\), and therefore its unique Sylow \(p\)-subgroup \(P\). Then \(t\) normalizes \(P\cap Y=\langle s\rangle\) since \(|Y|_p=p\). Thus \(\langle s,t\rangle\) is a \(p\)-subgroup of \(Y\) and \(\langle t\rangle=\langle s\rangle\). This contradicts the first assertion because \(U\ne1\).

## 4. Comparing the three words

Let \(a,b\in D\) satisfy \(a+b=2\), and write \(\sigma(x)=t^{-1}xt\) on \(U\). The elements
\[
 K_1=s\,\sigma^3(a^{-1})s^{-2},\quad
 K_2=s^3\,\sigma^2(ab^{-1})s^{-1},\quad
 K_3=s^2\,\sigma(b)s^{-3}
\]
satisfy \(tK_2^{-1}t=K_3t^2K_1\). To check it, \(a^{-1}s a b^{-1}s b=s^2\) gives \(ab^{-1}=s^{-1}a s^2 b^{-1}s^{-1}\). Use additive notation on \(Q\), put \(\lambda(z)=szs^{-1}\), and write \(v s^i=(v,i)\) in \(Y\). Then
\[
 (v,i)(w,j)=(v+\lambda^i w,i+j),\qquad t^j=((\lambda^j-1)y,j).
\]
Consequently
\[
 s^3 t^{-2}s^{-1}=t s^2 t^{-3},\qquad
 s^2=t^3s^{-1}t^{-2}s^3t^{-1},\qquad
 s^{-1}t^2s^{-1}=t s^{-2}t .
\]
The first components on the two sides are respectively
\((\lambda-\lambda^3)y,\ 0,\ (\lambda-\lambda^{-1})y\). Inserting the expression for \(ab^{-1}\) in \(K_2\) and making the three replacements gives \(K_2=tK_1^{-1}t^{-2}K_3^{-1}t\).

For the word \(K_j=s^i x s^{-k}\), write
\[
   K_j=u_j r_j v_j,\qquad u_j,v_j\in U,\quad r_j=s^{c_j},\quad
   u_jv_j=x,\quad c_j=i u_j-k/v_j\in\mathbb F_p^\times.
\]
In fact its translation part is \(i-k/x\), nonzero since \(k/i\in\mathbb F_p^\times\setminus\{1\}\) in all three cases. Choose \(u_j\) so that \(u_j(i-k/x)\in\mathbb F_p^\times\). The factorization of \(K^\times\) gives this choice.

Substitution gives
\[
 \begin{aligned}
 t r_2^{-1}t &= w_1 r_3 w_2 t^2 r_1 w_3,\\
 w_1&=(t v_2t^{-1})u_3,\qquad
 w_2=v_3(t^2u_1t^{-2}),\qquad w_3=v_1(t^{-1}u_2t).
 \end{aligned}                                                    \tag{4}
\]
Replace \(a,b\) by \(a^p,b^p\), which still sum to 2. The new factorizations use \(u_j^p,v_j^p\) and unchanged \(c_j\), as \(\sigma\) commutes with powering. Thus the same identity holds with \(w_j^p\). Cancellation yields
\[
 w_2^{-p}r_3^{-1} w_1^{1-p} r_3 w_2
     = t^2(r_1 w_3^{p-1}r_1^{-1})t^{-2}.
\]
Both sides lie in \(H\cap H^{t^{-2}}=U\). Hence \(r_1 w_3^{p-1}r_1^{-1}\in U\). By (3), \(w_3^{p-1}=1\), giving \(w_3=1\) by coprimality. The left side equals 1. The same reasoning with \(r_3\) gives \(w_1=1\), hence \(w_2=1\). These are the word identities compared in [ThreeNormalFormsComparisonWord](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder/ThreeNormalFormsComparisonWord.lean) and [ComparisonUnitsVanish](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder/ComparisonUnitsVanish.lean).

## 5. Inversion

Set \(i=c_1,j=c_2,k=c_3\). By (4), \(t s^{-j}t=s^k t^2 s^i\). In \(Y\) this gives
\[
       i+j+k=0,\qquad
       (1+\lambda^{1+i+k}-\lambda^k-\lambda^{k+1})(\lambda-1)y=0.
\]
Write \(f\) for the polynomial in the first parenthesis, using exponents modulo \(p\). The vector \(f(\lambda)y\) lies in \((\lambda-1)Q\) since \(f(1)=0\), and is fixed by \(\lambda\). It is zero, since the sum \(1+\lambda+\cdots+\lambda^{p-1}\) kills that image and acts as multiplication by \(p\) on fixed points. Multiplication by \(-\lambda^{-k-1}\) gives
\[
 (1+\lambda^{-1}-\lambda^i-\lambda^{-k-1})y=0,
 \qquad\text{equivalently}\qquad
                   s^i t^{-i-1}=t^{-k-1}s^k.                      \tag{5}
\]
The second equality follows directly from the coordinates in §4.

If \(v=t^{-i-1}\ne1\) then \(U^{s^i v}\) lies in \(H^v\) by the left side of (5) and in \(H\) by the right side. By (3) it lies in \(U\). Since \(v\) normalizes \(U\), this contradicts (3) for \(s^i\). Therefore \(i=-1\). Now \(-1=u_1-2/v_1\) gives
\(2-\sigma^3(a^{-1})=v_1\in D\). Thus \(a\mapsto\sigma^3(a^{-1})\) preserves \(\mathcal X=\{a\in D:2-a\in D\}\). Iterating it \(p\) times gives inversion, since \(p\) is odd and \(\sigma^p=1\). This proves the needed conclusion of [GroupInversionClosure](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder/GroupInversionClosure.lean) directly with the original \(y\).

## 6. Finishing the implication

Section 2 gives \(a\ne1\) in \(\mathcal X\). Put \(h=1-a\) and \(x_j=1+jh\). We have \(x_{-1},x_0,x_1\in D\). For three consecutive members \(x_{j-1},x_j,x_{j+1}\) in \(D\), the ratio \(x_{j+1}/x_j\) lies in \(\mathcal X\), with partner \(x_{j-1}/x_j\). Its inverse lies there too, with partner \(x_{j+2}/x_{j+1}\). Hence \(x_{j+2}\in D\). All \(p\) values therefore lie in \(D\). The polynomial
\[
                 \prod_{i=0}^{q-1}(1+h^{p^i}Z)-1
\]
vanishes at every element of \(\mathbb F_p\). Its degree is \(q<p\), and its leading coefficient \(h^m\) is nonzero. This violates the root bound and proves §3.

## 7. Arithmetic use

Field elements, coset labels, pairs and all actions are finite tables. The moment identity needs at most \(M^2\) pairs, with the inverse checked by multiplication in the field. In degree three a list of \(p\) cubics, the \(p\) possible roots in the prime field, and division with remainder modulo the chosen cubic suffice. Cyclicity follows by choosing for each prime an element with maximal primary part of its order in the commuting group, taking powers to isolate these parts, and multiplying. Every element is a root of \(X^d-1\) for the resulting order \(d\), forcing \(d=M-1\). The polynomial root bound itself follows by successive division by \(X-a\) at distinct roots.

The norm and root arguments need products of at most \(q\) factors and the subgroup calculations use a fixed number of table words with exponents evaluated modulo the respective element orders. Both iterations in §§5–6 have length at most \(p\). For the group application \(M=|P|\le |G|\). The matrix and field tables can also be built by the bounded construction in [the reduction](Reduction.md). Induct on the length of a checked partial list with its computation trace existentially quantified. The entries, maps, equalities and integer inequalities verified at each step use only finite searches. Thus (1)–(5) and the contradiction require no ordering or approximation of general algebraic numbers.
