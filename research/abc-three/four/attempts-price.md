# A sufficient test for a smaller elimination degree

17 December 2026 UTC. This is an exploratory calculation for a later argument. It is independent of the [frozen abc proof](../../abc/drafts/assembled-02/abc.tex), SHA-256 `7b2fff0ef3c37731635c62eda8ab6ea8688be4722cc173e1d957c81d7e186bd0`. The test below is conditional. I do not know how to obtain the required noncancellation in the space of simultaneous auxiliary polynomials. At present the argument gives no reduction in the number of exponentiations.

## AX-01. Why the rates in the proof matter

In the [shorter slot calculation](obstruction-scales.md), already \(s=2^{4N}\), \(L=2^{12s\log_2s}\). A degree loss of size \(L\) can be reduced to a logarithm in the bound on the number of rows. A loss of this size in the ratio of jet order to tested degree is more serious. The aperture in §4 satisfies \(\beta\le\rho\gamma/(4L_0)\) and \(\gamma=10^{-4}/(4C_*)\). To apply the rank cut of §8 with this aperture one needs \(\beta\lambda B>4\log 4\), even before the other costs. With \(C_*/\rho\) a large power of \(L\), \(B\) is correspondingly large. The expanded output alphabet also needs \(\lambda C_{\rm mask}\ge 10J/\beta+1\). The target cost in §6 contains \(e^{L_+/32}H/k\), requiring a large \(k\) in this proof. This is followed by the number of input coordinates, the number of channels and \(\log c\) exceeding \(e^{150nB}\). A smaller count of slots and a smaller value of \(\log L\) alone therefore do not remove two exponentiations. To approach the three-level constant in [the separate argument](../../abc/notes/alpoge-criterion.md) would require a substantially different treatment of these losses or an independent proof of the quantified prime-vanishing criterion.

A direct attempt to fix most of the digits as coefficients instead of variables runs into a different difficulty. If one chooses a very large radix length \(k\) to make each fixed coefficient at most \(\exp(e^{-150X}H)\), a single dense variable of degree \(kT\) in the Taylor block contributes order \(\log k\) to the logarithm of its row to column ratio at ordinary column cutoff \(\rho T\). The present bounds require \(\log(r/d)\le n=X/B\). Thus lengthening the digit string and treating that string as the coefficients of one ordinary polynomial is insufficient. If one introduces a variable for \(\theta^k\), agreement on jets has to be proved also for increments normal to the relation between the two ordinary variables. Replacing formal powers only at the center gives no such proof.

## AX-02. Distribution coordinates

Here is a possible way to avoid the large degree \(L\) under an additional explicit condition. Write \(P=p^{s-1}\), assume \(p>2A\), and let \(F\in\mathbf F_p[X]\) be any homogeneous scalar polynomial of weight \(D=2AP\) on two Witt vectors of length \(s\). All weights and invariant derivatives are those of §3 of the article. Use the graded dual algebra of §5 with product dual to Witt addition. Write \(\epsilon_{ij}\) for extraction of the power \(p^j\) of the base of vector \(i\), with other exponents zero. Through weight \(D\) it suffices to take \(0\le j<s\). For \(0\le h<s\),
\[
          \epsilon_{ij}^{p^h}
          =\text{extraction of }X_{i,h}^{p^j}.
\]
Indeed in the product of \(p\) copies of a coefficient functional the terms of the iterated addition polynomial split into orbits under cyclic shift. After identifying the \(p\) input vectors, only the constant exponent lists contribute. The resulting polynomial uses multiplication by \(p\) on Witt vectors, hence \(pX=V(X_r^p)_r\) as in §3. In the comparison of coefficients the exponents have all been multiplied by \(p\). This proves the step from slot \(h\) to \(h+1\) and yields \(\epsilon_{ij}^{p^s}=0\).

Ordinary monomials in the \(\epsilon_{ij}\) with exponents below \(p^s\) form a basis in each degree in range. To see this, write exponents in base \(p\) and use the preceding identities. The product of these digit extractions has nonzero diagonal coefficient on the corresponding monomial in the slot variables, with the factorials of the digits as factors. Indeed the equal-energy terms use ordinary addition slot by slot, so the equality follows by expanding the base-\(p\) powers. A term involving a carry has smaller energy on the input than on the output. Thus the full matrix is triangular, with as many basis vectors as monomials. This is also the argument in the second specialization in §5 before imposing the channel cutoff, with the first specialization undone.

Write \(x_i=X_{i,0}\), and define the distribution series
\[
 B(t)=\sum_{a\ge0} t^a B_a,\qquad
       \langle B(t),G\rangle=G((t^{p^h}X_{i,h})_{i,h}).
\]
Only terms through \(D\) need ever be formed. For a homogeneous distribution \(V\), the pairing \(\langle V B_{D-\deg V},F\rangle\) is a linear combination of the invariant derivatives of weight \(\deg V\), with the coefficients of \(V\). We shall allow coefficients in \(\mathbf F_p[x_1,x_2]\), treating these bases as parameters outside the pairing.

For \(j\ge0\), modulo the ideal generated by \(\epsilon_{i,\ell}\) for \(\ell<j\), the series has only powers of \(T=t^{p^j}\) and satisfies
\[
 T\frac{dB}{dT}
   =\sum_{i=1}^2\sum_{h=0}^{s-1-j}
              x_i^{p^{j+h}}\epsilon_{ij}^{p^h}T^{p^h} B.
 \tag{1}
\]
To verify the quotient assertion, transpose the map taking each slot of a Witt variable to its \(p^j\)-th power. It preserves addition, kills the earlier generators, and sends the others to the generators with second index reduced by \(j\). The monomial basis proves the assertion on the kernel. In the surviving degree range one can ignore slots above \(s-1-j\), since \(D/p^j<p^{s-j}\). Thus in the quotient the series is the original construction on the coordinates \(X_{i,h}^{p^j}\) with grading parameter \(T\). For its derivative, replace \(T\) by \((1+v)T\) and take the coefficient of \(v\). This amounts to adding the Witt difference to the old argument. The coefficient of \(v\) in slot \(h\) of that difference is \((Tx_i^{p^j})^{p^h}\). Indeed the corresponding ghost changes to first order by \(p^h\) times the old ghost, and at zero the triangular ghost of the difference has linear term \(p^h\) times that slot. Divide over the integers, then reduce. Applying the first distribution identity proves (1).

## AX-03. A conditional coefficient extraction

Among dual monomials of weight \(D\) giving nonzero pairing with \(F\), write their exponents as
\[
 e_{ij}=h_j a_{ij}+r_{ij},\quad h_j=P/p^j,\quad
 0\le r_{ij}< h_j,\quad l_j=a_{1j}+a_{2j}.
\]
Take the lexicographically largest profile consisting, in increasing \(j\), of the triples \((l_j,r_{1j},r_{2j})\). Define
\[
 U_j=x_1^P\epsilon_{1j}^{h_j}+x_2^P\epsilon_{2j}^{h_j},
 \quad Q_j= U_j^{l_j}\epsilon_{1j}^{r_{1j}}\epsilon_{2j}^{r_{2j}},
 \quad Q=\prod_{j=0}^{s-1}Q_j .
\]
If \(\langle Q,F\rangle\ne0\), the base equation of Proposition 10.1 can be chosen of degree at most \(2A\) before padding. Moreover all multipliers can be taken in the bases alone.

To prove this, start with the expressions \(\langle V B_{D-\deg V},F\rangle\) for \(\deg V\le b=3sP\). Suppose the corresponding expressions with a fixed prefix \(Q'\) multiplied into \(V\) are already represented by the allowed derivatives with coefficients in the bases, for remaining \(V\) of weight at most \(b\), initially the empty prefix. Suppose also that the prefix includes all \(Q_\ell\) for \(\ell<j\). Then in the pairing any further multiple of an earlier \(\epsilon_{i,\ell}\) vanishes. Every such multiple has lexicographically larger profile on reaching weight \(D\), since an increase of a lower residue either raises that residue or adds to its top quotient. Multiplying by a further monomial cannot lower the first changed triple. Thus (1) is available inside this pairing.

In (1) the term of \(T\)-shift \(h_j\) is exactly \(U_j T^{h_j}B\). All other shifts cost weight at most \(P/p\). Taking the coefficient of \(t^{D-\deg (Q' V)}\) gives the desired pairing with \(U_j\) added to the prefix from the pairing with the existing prefix and pairings with extra monomials of weight at most \(P/p\). If \(V\) contains an earlier generator the assertion follows by vanishing, otherwise the required power of \(t\) is a multiple of \(p^j\). Use zero for a negative residual coefficient index. This extends the prefix by \(U_j\) at cost at most \(P/p\) in \(b\). Repeat \(l_j\) times and append the two lower powers directly at cost less than \(2P\). The total loss is at most
\[
                   (2A)P/p+2sP<3sP .
\]
At the end take \(V=1\). Since \(\deg Q=D\) in the dual grading, \(B_0\) is the unit and the result is the base polynomial \(\langle Q,F\rangle\), homogeneous of degree \(\sum_j l_j\le 2A\) in \(x_1^P,x_2^P\). Taking homogeneous components if necessary bounds every multiplier in total degree by \(2AP\). All operations in this test are finite on the specified ranges.

The missing condition is genuine for general homogeneous polynomials. For instance take \(s\ge2,\ 2A=2\) and prescribe the functional \(F\) on the degree \(2P\) monomial basis to have values \(1,-1\) respectively on
\[
       \epsilon_{1,0}^{P}\epsilon_{2,1}^{P/p},
             \qquad
       \epsilon_{2,0}^{P}\epsilon_{1,1}^{P/p},
\]
and zero on the other basis members. The pairing in the test vanishes, since the two indicated terms acquire the identical coefficient \(x_1^P x_2^P\). This example shows failure of the proposed test. It asserts nothing about the existence of another low-degree base equation. In particular it is not a counterexample to elimination. To apply this route one needs control of angular cancellations in the actual auxiliary space, or a replacement allowing small positive-slot multipliers. None of these additional conditions has been used in R29.
