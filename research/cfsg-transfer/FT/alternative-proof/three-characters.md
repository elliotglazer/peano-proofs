# A three-character obstruction at the coherence step

The mathematical input here is a hypothetical additive isometry on just three induced characters, together with a mixed-support calculation. The conclusion determines its images on those three characters, with their signs. This replaces the size estimate for the auxiliary coefficient in [MathComp PF10, lines 403–466](https://github.com/math-comp/odd-order/blob/8237e74c6f22ecde1f6b0f07350d0d30d0e03169/theories/PFsection10.v#L403-L466), the succeeding choice between two possibilities for the image of a reducible induced character, and the summation of the bridge identities. It draws on the integral correction and parity argument in the earlier B1 manuscript on the signed row, §§3 and 8. The hypothesis of coherence is essential to this shortened derivation. The B1 manuscript proves its own fixed-row formula without assuming coherence, in a more restrictive local setting.

## 1. Inputs and output

Use \(K=M'\), \(A=W_1\), \(B=W_2\), \(W=A\times B\), \(e=|A|\), \(f=|B|\). Assume

* \(G\) has odd order and \(M=K\rtimes A\le G\) is solvable. The groups \(A,B\) are cyclic of orders greater than one, \((e,|K|)=1\), and \(C_K(a)=B\le K'\) for each \(1\ne a\in A\).
* \(W^\circ=A^\#B^\#\) has trivial intersections with its conjugates outside \(W\). With the linear characters \(a_i,b_j\) of \(A,B\), indices 0 principal, we have an orthonormal array of signed irreducibles \(\eta_{ij}\) of \(G\), \(\eta_{00}=1\), and
  \[
    \operatorname{Ind}_W^G((a_i-1)(b_j-1))
       =\eta_{ij}-\eta_{i0}-\eta_{0j}+1.                       \tag{1}
  \]
  We write \(C_j=\sum_i\eta_{ij}\). Power changes on the array act on indices as on \(a_i,b_j\). When \(f\) is prime and \(G\) is perfect, as here for a minimal simple odd group, the array is constructed in [Coherence, §2](../coherence/README.md).
* On class functions supported on \(K^\#\) together with the \(M\)-conjugates of \(W^\circ\), let \(\tau\) preserve inner products and send virtual characters to virtual characters. It is linear there. On \(K^\#\) the extension is by constant value on the associated packets in \(G\), zero elsewhere, and preserves the mean over the respective groups and commutes with conjugation of values. Write \(\Delta\) for the union of those packets. On the mixed part it is extension by conjugacy on the mixed classes, zero elsewhere. The two unions are disjoint. These are the relevant Dade properties. The mean assertion follows when each \(M\)-class has packet proportion in \(G\) equal to its own proportion in \(M\), equivalently by applying isometry to its indicator.

Write \(\rho=\operatorname{Ind}_K^M 1\), inflated from the regular character of \(A\). Take any nonprincipal linear character \(\gamma\) of \(K\), which exists by solvability and \(K\ne1\). The \(A\)-action is free on the nonprincipal linear characters, since \(C_{K/K'}(a)=1\) by coprime lifting. Thus \(\zeta=\operatorname{Ind}_K^M\gamma\) and \(\bar\zeta\) are distinct orthogonal irreducibles of degree \(e\). Indeed, distinct orbits yield orthogonal inductions by restriction, and no odd order element can exchange a character with its distinct dual.

Fix one \(j\ne0\). Section 2 constructs an \(A\)-invariant signed irreducible \(\theta_j\) of \(K\) with signed degree \(D=1+ek\), \(k\) even and nonzero. Set \(\mu_j=\operatorname{Ind}_K^M\theta_j\). Suppose \(\nu\) sends the integral span of
\[
                   \zeta,\quad\bar\zeta,\quad\mu_j
\]
additively and isometrically into the integral virtual characters of \(G\), and agrees with \(\tau\) on degree zero there. Full coherence on the family induced from \(K\) certainly implies this, since negative signs are allowed in the span. Set \(\chi=\nu\zeta\).

**Conclusion.** With the indicated signs,
\[
  \boxed{\quad
  \nu\bar\zeta=\bar\chi,\qquad
  \nu\mu_j=C_j,\qquad
  H:=\tau(\zeta-\rho)=\chi-C_0 .
  \quad}                                                        \tag{2}
\]
Here \(\chi\) is a signed irreducible outside the array. In particular
\[
 \tau(\mu_j-D\rho)=C_j-D C_0,\qquad
 \tau(\mu_j-D\zeta)=C_j-D\chi.                                   \tag{3}
\]
Thus \(\chi(g)=C_0(g)\) off \(\Delta\), an odd integer whenever \(g\) also has order prime to \(e\). The value conclusion uses neither a global complex-linear extension of \(\nu\) nor any agreement of \(\nu\) on a degree-nonzero input with \(\tau\). In particular \(\rho\) is never an input to \(\nu\).

## 2. The local signed character and one congruence

Every element of \(M\setminus K\) is conjugate into \(BA^\#\). Its part on the primes dividing \(e\) projects with unchanged order into \(A\), hence is conjugate by \(K\) to its projection by coprime conjugacy for the cyclic subgroup. The complementary part is then in \(C_K(a)=B\). If \(ba\) is conjugated back into \(BA^\#\), the projection \(a\) is unchanged and the conjugator centralizes \(a\), so lies in \(W\).

Let \(\beta\) generate the dual of \(A\), inflated to \(M\), and put \(\omega=\operatorname{Ind}_W^M b_j\). The virtual character \((\beta^t-1)\omega\) has squared norm 2 for every \(0<t<e\). Indeed this is induction of the corresponding product on \(W\), supported there on \(BA^\#\), where the returning conjugators were just determined. In the permutation of irreducibles by twisting with \(\beta\), the two unit coefficients at \(t=1\) must have opposite signs in one cycle, since the sum of the coefficients in each cycle vanishes. They are adjacent, since adding the translate by \(\beta\) still gives squared norm 2 at \(t=2\), requiring a cancellation. Thus
\[
           (\beta-1)\omega=(\beta-1)\psi_j
\]
for a signed irreducible \(\psi_j\) of \(M\). The same equality holds with every positive power of \(\beta\) in place of \(\beta\). The cycle has length \(e\) by the nonzero norms. Consequently the restriction \(\theta_j=\psi_j|_K\) is signed irreducible, by summing the inner products with the \(e\) twists. It is invariant under \(A\). Evaluation gives
\[
        \psi_j(ba)=b_j(b)\qquad (b\in B,\ a\in A^\#).
\]
A character of degree one could not have this dependence on \(b\in K'\), so \(|D|>1\). On \(A\) the signed character equals 1 off the identity, giving \(\psi_j|_A=1+k\operatorname{reg}_A\) with \(k\) integral. The oddness of its degree in absolute value gives \(k\) even. No nilpotence assumption on \(K\) enters this construction.

Put \(Y_j=\tau(\mu_j-D\rho)\). In the integral virtual character lattice,
\[
                    Z=\frac{Y_j-C_j+C_0}{e}\quad\text{is integral}.   \tag{4}
\]
Indeed \(\psi_j-1-k\rho\) vanishes at 1, equals \(\theta_j-D\) on \(K\), and has value \(b_j(b)-1\) on \(ba\) for \(a\ne1\). Thus its extension is \(Y_j/e\) plus the extension of \(b_j-1\) from the mixed classes. By summing (1) over \(i\), the latter extension equals \(\eta_{0j}-1-(C_j-C_0)/e\). Hence \(Z=\tau(\psi_j-1-k\rho)-\eta_{0j}+1\). The hypothesis that the extension of this one mixed virtual character is integral is used exactly here.

In fact \(Z\) is real. Choose the conjugate signed character at the distinct index \(\bar j\), so that \(Y_{\bar j}=\bar Y_j\) and \(C_{\bar j}=\bar C_j\). By (4) the difference \(Y_j-\bar Y_j\) agrees with \(C_j-C_{\bar j}\) modulo \(e\). Its squared norm is \(2e\) by isometry and the two distinct \(A\)-fixed restrictions. For distinctness, equality of the restrictions would make the two signed characters twists of one another by restriction and reciprocity, contradicted by the values on \(BA^\#\). Each of the \(2e\) unit entries in the column difference costs at least one in squared norm, with a unique minimizing integer in its residue class since \(e\) is odd. Hence the differences agree and \(Z=\bar Z\).

## 3. The small norm that forces the principal column

Use the ordinary inner product, denoted by brackets. Everything below takes place in the integral lattice with its orthonormal irreducible basis. In particular all inner products are integers.

The difference \(\chi-\nu\bar\zeta=H-\bar H\) is anti-invariant under conjugation and has squared norm 2. Its two signed units therefore form a dual pair with opposite coefficients, proving \(\nu\bar\zeta=\bar\chi\). Indeed the only self-dual irreducible in odd order is 1, by inversion of classes and the character table, and this unit cannot occur. Neither unit is in the array. For any virtual character \(T\) supported away from the mixed classes, its coefficients \(t_{ij}=[T,\eta_{ij}]\) satisfy
\[
                  t_{ij}=t_{i0}+t_{0j}-t_{00}                       \tag{5}
\]
by (1). A nonzero entry in such a matrix with \(t_{00}=0\) costs at least \(\min(e,f)>2\) entries, since a nonzero difference within the first row persists in all rows and likewise for columns.

Put \(\Xi=\chi-H\). This is real, and \([\Xi,1]=1\) since the extension preserves means and \([H,1]=-1\). With \(t=[\Xi,\chi]=[\Xi,\bar\chi]\), the identity \(\|H\|^2=e+1\) gives
\[
                        1+2t^2\le\|\Xi\|^2=e+2t.                    \tag{6}
\]
Agreement at degree zero on \(\mu_j-D\zeta\) gives \(Y_j=\nu\mu_j-D\Xi\). Since \(\mu_j\) is orthogonal to \(\zeta\), pairing (4) against \(\chi\) gives
\[
                            e[Z,\chi]=-Dt.                          \tag{7}
\]
This is the key divisibility. As \(D\equiv1\bmod e\), we have \(e\mid t\), and (6) forces \(t=0\). In particular \([Z,\chi]=0\).

For \(u=[H,\eta_{0j}]\), (5) gives \([H,C_j-C_0]=e(u+1)\). Also \([H,Y_j]=eD\) by isometry on \(K^\#\). Hence
\[
                ek-u=[H,Z]=-[\Xi,Z]\quad\text{is even}.             \tag{8}
\]
Indeed \([Z,1]=(1-D)/e=-k\) is even, and all remaining terms in the inner product of two real virtual characters occur in dual pairs. Thus \(u\ne-1\). The coefficients of \(\Xi\) in columns \(0,j\) differ by \(u+1\) up to sign in each row, so each row costs at least one in squared norm. By (6) their total budget is exactly \(e\). Each row costs one and no coefficient survives outside the array. In the first row the principal coefficient is 1, forcing all the other entries there to vanish. Now (5) for \(H\), together with the absence of \(\chi\) in the array, says each other row of \(\Xi\) has the form
\[
                              (v,\ v-1,\ldots,v-1).
\]
Its cost is one only for \(v=1\), since \(f\ge3\). Thus \(\Xi=C_0\). Finally \(\nu\mu_j=Y_j+D C_0\equiv C_j\bmod e\) by (4), and its squared norm is exactly \(e\). The same least-cost argument gives \(\nu\mu_j=C_j\). This proves (2) and (3).

## 4. Evaluation off the packets

For \(g\notin\Delta\), (2) yields
\[
                   \nu\zeta(g)=\sum_i\eta_{i0}(g).
\]
If \((|g|,e)=1\), each summand is an integer. An automorphism of the cyclotomic field fixes the summand if it fixes the \(e\)-th roots by the action on the array, or if it fixes the roots of order \(|g|\) by the character value formula. Those two groups generate the whole Galois group by the Chinese remainder calculation. Each summand is thus a rational algebraic integer. The term at \(i=0\) is 1, and the others give equal integers in distinct dual pairs. This proves the claimed oddness.

Now use the primality of \(f\), so far needed only for the given construction of the array. Equation (3) at any fixed \(g\notin\Delta\) gives \(C_j(g)=D C_0(g)\). Power changes of the cyclotomic field fix \(C_0(g)\) as a sum over all \(i\), and act transitively on the nonzero column indices. Consequently the equality holds for **every** \(j\ne0\) at this same \(g\). This uses no further coherent images, and does not require a prior proof that \(\Delta\) is closed under powers.

Write \(T=C_0+D\sum_{j\ne0} C_j\). We have \(\|T\|^2=e(1+(f-1)D^2)\) by orthogonality, and \(T(g)=(1+(f-1)D^2)\chi(g)\) outside \(\Delta\). Thus
\[
 \begin{aligned}
 \frac{\#\{g\notin\Delta:(|g|,e)=1\}}{|G|}
   &\le\frac1{|G|}\sum_{g\notin\Delta}|\chi(g)|^2\\
   &\le\frac{e}{1+(f-1)D^2}
   <\frac{3e}{2f(2e-1)^2}\le\frac{9}{50f}.                      \tag{9}
 \end{aligned}
\]
All squared values can be replaced by their rational averages over cyclotomic embeddings. The strict inequality retains the \(+1\) in the preceding denominator, uses \(f/(f-1)\le3/2\) and \(|D|\ge2e-1\). The last inequality amounts to \((e-3)(12e-1)\ge0\).

For a free partner the count in [Frobenius partner, §§1 and 4](../FrobeniusPartner.md), with \(p=f\), bounds the same proportion strictly below by \(11/(21f)\). This contradiction uses just the three assumed coherent images. The regular-character projection in that note is an independent estimate when coherence is assumed on the whole family.

## 5. Finite arithmetic and accounting

The input list consists of the packets on \(K^\#\), the mixed classes, the signed array, ordinary character tables and the virtual-character extension on the four local functions appearing in the calculation. Explicitly these are \(\zeta-\rho,\mu_j-D\rho,\bar\mu_j-D\rho,\psi_j-1-k\rho\), with their conjugates where needed. Equations (4)–(8) are integer computations in at most \(|G|\) coordinates. The choice of an adjacent pair of unit coefficients is a search through a twisting orbit of size at most \(e\). The coprime conjugacy and fixed-point statements concern solvable groups and follow by induction on the normal factor, reducing modulo an invariant elementary abelian subgroup and averaging there, as in [Frobenius partner, §1](../FrobeniusPartner.md). The argument about \(|g|\) uses power changes of the same bounded cyclotomic ring as [ordinary characters](../ordinary-characters/README.md). No analytic norm comparison is needed.

For the trial in the research plan, the same argument handles all three local labels III, IV and V once the inputs of §1 hold. There are no exceptional small values of \(e\) or \(f\) in this step. The existence of those packets, their separation from the opposite side and the existence of a compatible partner are separate group-theoretic obligations. Sections 1–4 do not derive them. The free-partner count supplies the lower estimate needed by (9). The nonfree case requires a separate argument. The [comparison](README.md) identifies where these premises occur in the two developments.
