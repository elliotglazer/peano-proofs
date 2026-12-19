# Closing review of the marked comparison in Chapters 27, 28 and 31

The assembled revisions preserve the conclusions of VI.21.1–7. In particular the normalization now retains the original exchange itself. I found no remaining issue in these changes.

## VI.21.8 · Returning to the prescribed exchange

In Chapter 27:174–194, distinguish the temporary \(s_0\in P_L^\#\) from the \(s\) in `t03:data`. Transport the auxiliary configuration using the fixed point of \(Y\) and its image under \(s_0\). These points differ because their point stabilizers in \(L\) have odd order. The transported \(s'\) and the prescribed \(s\) exchange the same ordered pair, so \(ss'\in V\) by Chapter 20:11–25. The cyclic group \(V\) has odd order \(n\). Take \(a=(ss')^{(n+1)/2}\). Since \(s'\) inverts \(V\), left conjugation gives
\[
 as'a^{-1}=a^2s'=(ss')s'=s .
\]
This conjugates the **whole** transported configuration, preserving \(Y\in X\), the relation of \(v\) with \(Y,J\), and the regular action of \(J\) on the transported eight. It fixes \(t\) and preserves both Sylow points since \(a\in V\le T\). The three translates of \(s\) under \(Y\) are exactly \(P_L^\#\), also for \(Y^{-1}\). Thus \((sY)^3=1\) survives the sign choice at lines 240–245. The two scalar coordinate changes there and at lines 270–280 fix \(0,\infty\), preserve the law and commute with the torus action. They relabel the permutation representing the prescribed \(s\).

## VI.21.9 · The four substitutions

In `t03:linear` (Chapter 27:373–403) the values at \(0,1,-1\) have already been evaluated. For every other \(x\), all four arguments \(x,-1/x,1/x,-x\) exist and differ from \(1\). With \(\zeta(x)=(x+1)/(x-1)\), one has
\[
 -\zeta(x)=\zeta(1/x),\qquad -\zeta(-1/x)=\zeta(-x).
\]
The second relation at the first two arguments and the first relation at the last two therefore give, in order,
\[
 (x-1)^aG_1(-x)+G_1(1/x)=-\lambda,\qquad
 G_1(-x)+(1+1/x)^aG_1(1/x)=-\lambda .
\]
Here \(a\) is even. The determinant is \(((x^2-1)^a-x^a)/x^a\). A zero would force \(x^2-1=\pm x\), impossible since \(5=-1\) is nonsquare. Solving for the first component and replacing \(x\) by \(-x\) gives precisely \(\lambda Q_a(x)\). The substitution applies at \(a=e\) and \(a=\sigma+1\) by Chapter 27:70–80. At Chapter 29:55–67, \(B_1(x)=B_1(\zeta(x))\) gives the homogeneous system at \(a=2\) with both off-diagonal entries \(-1\). Its determinant is unchanged and forces \(B_1=0\). The two cases \(yz=0\) in `t03:thompson` are handled separately, so Chapter 28 receives the identity on every required pair.

## VI.21.10 · Exponents in the finite test

For Chapter 28:208–276 and 441–450, put \(c=3^A,\ m=\max(3,\ell)\) and \(\lambda=\lfloor m/\ell\rfloor\). The range \(0\le i\le m\) covers \(Z_0,\ldots,Z_3\) in \(P\) and the final \(Z_\ell\) in \(C_{\ell-1}\). Write \(i=r+k\ell\), \(0\le r<\ell\). For the positive shift use \(z=w\). For the negative shift use \(z=w^{c^\lambda}\). Then, by \(\ell j\equiv\pm A\bmod f\), the \(i\)-th iterate is the \(c^k\)-th or \(c^{\lambda-k}\)-th power of \(w^{\sigma^r}\), respectively. This works at zero and takes \(w=-1\) exactly to \(z=-1\). Both exponents in `t03:shift` are bounded by \(3^{14\cdot3}\), since \(\lambda=3\) for \(\ell=1\) and \(1\) otherwise.

The binomial in `t03:bin` has positive degree \(|c-(-2)^\ell|\) or \(|1-c(-2)^\ell|\), each nonzero by parity and at most \(2^7 3^{14}+1\). Inverting the unit for a negative exponent is legitimate because every \(C_i\) is tested nonzero. The extra factor \(c\) on the coefficient degrees in the negative case is already included in \(3(2^\ell-1)c^{\lambda+1}\). These ranges agree with `independent.py` lines 264–293 and `exponent.py` lines 157–183. The distinction matters because \(3^{42}\) exceeds a 64-bit unsigned bound. The proof uses bounded integer powering in I.1.4. This is a check of the changed bounds and their consumers, without a new replay of the fixed tests.

## VI.21.11 · The two markings

Chapter 31:18–84 applies the argument on the given table and on the fixed matrix group. On the latter, Chapter 30:366–424 gives the full marked centralizer because \(aF(a)\in\langle t\rangle\) implies \(a\in A_\alpha\cap A_\beta=\langle t\rangle\), hence \(aF(a)=1\), and the factor orders exhaust the two-cell count. Both tables meet `t03:data` by the applications in VI.21.1–5. In particular Chapter 21:207–220 lifts a coset fixed by a nonidentity \(v\in V\) using a prime-order subgroup of \(\langle v\rangle\) on the \(q^2\) representatives. Its only fixed representative can be the identity. For \(t\) the fixed representatives lie in \(X\le M\). This gives the free actions needed for the scalar law. The ordinary signed column and calculation of inverters of an element of order seven apply to each table separately.

VI.21.8 permits the prescribed exchange on each side. Chapter 29 compares the resulting permutations after the two independent recodings \(\lambda_G,\lambda_H\). The bijection \(\pi=\lambda_H^{-1}\lambda_G\) goes from the first point set to the second. Thus \(\rho_H(\psi(x))=\pi\rho_G(x)\pi^{-1}\) preserves products in the original order. The fixed group is perfect and centerless by Chapter 30:439–484. Its derived central quotient has singleton cosets, giving exactly the label list of Chapter 31:86–99 at tag \(2\), index \((14,0,3,f)\).

## VI.21.12 · Ranks and input labels

Chapter 31:148–171 uses III.15.5 in dimension two. The odd rank-two case permits \(q=5\) with the alternating tag and excludes \(q=9\) by residue. The binary case has \(2^d\ge8\). Hence all other linear entries there have rank slot \(1\). The nonsoluble rank-three case uses the actual centralizer via `a01:reduction` and the local proof at Chapter 31:113–146.

The arithmetic ranks in Chapter 31:191–209 are the second array of the catalogue input specification, lines 370–397. The argument uses only the input comparison in the proof of II.12.6. It does not require that corollary's involution graph hypothesis. The first three clauses and uniqueness of the remainders give the group law with identity label zero. For \(a\ne0\), \(r_a(0)=0\) and every nonzero label has a predecessor of smaller rank. The two products with the same output give \(gd=ag\), hence \(d=g^{-1}ag=a^g\) under Chapter 1:24–27. In any supplied normal subgroup containing \(a\), a missing label of least rank would be \(xd\) with both factors present. This bounded minimum proves simplicity on the supplied labels. The row \(a=0\) is unused. The nonabelian and Sylow hypotheses remain those of `a01:main`.

The output uses its own codes by I.1.2 and I.1.4. The list for a matrix or alternating answer is indexed by the input labels. The signed answer pulls generator images back and reindexes words and all four signed transitions by the input-to-matrix map. This preserves the product equations and transition endpoints of the catalogue test, lines 446–459 and 525–544, with the original \(n^2\) products unchanged.
