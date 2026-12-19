# All short-torus normalizers with the field group present

## 1. An auxiliary prime

Continue [12](12-free.md), so \(q=3^f,\ f\ge3\) odd and \(V\) is cyclic of order \(n=(q-1)/2\). We first obtain a prime \(\ell\) with multiplicative order \(f\) for three. Such a prime is eligible for 12, since \(f\) is odd and no exponent \(f/b\) with \(b\mid g\) prime can give \(1\) or \(-1\) modulo \(\ell\).

Here are elementary bounds and the prime calculation. Form the rational number
\[
           D=\prod_{a\mid f}(3^a-1)^{\mu(f/a)},
\]
where the exponent is the Möbius function, given by zero on multiples of prime squares and by inclusion-exclusion sign otherwise. The factor from the powers of three is \(3^{\varphi(f)}\) by counting residues coprime to \(f\). The remaining product is greater than \(1/2\), since after omitting denominator factors it is at least \(1-\sum_{j=1}^f3^{-j}>1/2\). For odd \(f\), \(\varphi(f)^2\ge f\) by the formula on each odd prime power. Also \(3^k>2k^2\) for every integer \(k\ge2\), starting at 2 and using \((k+1)^2<3k^2\). Hence \(D>f\).

The two-adic valuation of \(D\) is zero since all \(a\) are odd and \(\sum_{a\mid f}\mu(f/a)=0\). At an odd prime \(s\ne3\) let \(e\) be the order of three modulo \(s\). Unless \(e\mid f\) the valuation is zero. Otherwise, for \(j\mid f/e\),
\[
                    v_s(3^{ej}-1)=v_s(3^e-1)+v_s(j).
\]
This follows by expanding powers, first for exponents prime to \(s\) and then for successive \(s\)-th powers. Thus if \(f=e\) the valuation is \(v_s(3^e-1)\). If \(f>e\) it is one for \(f/e\) a positive power of \(s\), and zero otherwise. Indeed the constant terms cancel and in the sum over \(j\) expand \(v_s(j)\) as a sum of divisibility indicators for \(s^k\), each contributing zero unless \(f/e=s^k\). This also proves integrality. The primes with \(e<f\) therefore contribute a divisor of \(f\), proving the existence of \(\ell\) as claimed.

Let \(T\) be the Sylow \(\ell\)-subgroup of \(V\). By 12 (1), \(T\) is Sylow in \(G\), the normalizer of its order-\(\ell\) subgroup is \(N_G(V)\), and
\[
                          C_G(T)=V\langle t\rangle.              \tag{1}
\]

## 2. A two-dimensional obstruction

Use split coordinates with \(V\) acting by square scalars and \(s\) inducing \(x\mapsto-1/x\), as in 12 §1. Write \(\Gamma\) for the pure field group in these coordinates. It centralizes \(F\), normalizes \(V\), and acts faithfully on the order-\(\ell\) subgroup of \(V\). We prove for every \(1<A\le V\)
\[
 C_G(A)=\langle t\rangle\times(V\rtimes\Gamma_A),\qquad
       \Gamma_A=C_\Gamma(A),\qquad N_G(A)=N_G(V).                \tag{2}
\]
In \(H_t\) the formulas already hold. Indeed in the normalizer of the eigenline pair the odd field action cannot induce inversion on \(A\). Thus \(C_G(A)\) has Sylow subgroup \(\langle t\rangle\) by the abelian Sylow property, and a normal odd complement \(D\) with \(C_D(t)=V\rtimes\Gamma_A\). The group \(D\) is \(F\)-stable. First suppose \(\Gamma_A\ne1\). We will treat prime-order subgroups with trivial field stabilizer and then general subgroups in §3.

Let \(J=O_{\ell'}(D)\). By the same Fitting argument as in 07 §3, the image of the cyclic group \(T\) in \(D/J\) is normal, since the Fitting subgroup is an \(\ell\)-group in that cyclic group and contains its own centralizer. We claim
\[
                              [J,T]=1.                          \tag{3}
\]
The fixed group \(C_J(t)\) centralizes \(T\): it is normal in \(C_D(t)\), lies there with the normal subgroup \(T\) and intersects it trivially.

Take any elementary abelian factor \(B\) of a characteristic series of \(J\), of characteristic \(b\ne\ell\). It is invariant under \(T,F,\Gamma_A\). The fixed space of \(t\) is covered by \(C_J(t)\), so is centralized by \(T\). Therefore \(t\) acts by minus one on the moved summand \(B_*=[B,T]\), using the coprime averaging decomposition. As \(s\) and \(ts\) normalize \(T\),
\[
                      B_*=C_{B_*}(s)\oplus C_{B_*}(ts).
\]
Each summand has dimension at most one. For instance the first is contained in the image of \([C_{J_1}(s),t]\), where \(J_1\) is the numerator of the factor. This follows by lifting \(s\)-fixed points and applying \(t-1\), invertible on the desired summand. This commutator group lies in \(C_D(s)\cap L_s\), since the quotient \(H_s/L_s\) is abelian. Also
\[
                      C_D(F)\cap L_s=1.
\]
Indeed \(C_G(F)\cap L_s=W\rtimes(P\cap L_s)\) by the common torus formula of 01 §3. Its odd subgroup \(C_D(F)\cap L_s\) therefore lies in \(W\), and \(W\cap C_G(A)=1\) by the distinct split and nonsplit tori in \(L_t\). Consequently \(t\) acts fixed-point-freely on \(C_D(s)\cap L_s\), which is abelian and inverted by \(t\). It contains no element of order three by 12 §3, and hence is cyclic if nontrivial by the projective semisimple centralizer calculation. The same proof with \(ts\) gives the other bound.

If \(B_*\ne0\), the cyclic group \(T\) acts on it with a nontrivial image of \(\ell\)-power order, normalized by \(\Gamma_A\). After splitting the weights there are at most two distinct nontrivial weights. The odd group \(\Gamma_A\) cannot permute them nontrivially. It would therefore act trivially on the nontrivial cyclic image of \(T\), impossible since it acts faithfully on the order-\(\ell\) subgroup. This proves that \(T\) centralizes every such factor. As \(T\) has order prime to \(|J|\), fixed-point lifting through this series gives (3).

Now \(JT\) is normal in \(D\) and \(T\) is its unique Sylow \(\ell\)-subgroup by (3). Thus \(D\le N_G(T)\le N_G(V)\) by (1) and 12. This proves the centralizer equality of (2) when \(\Gamma_A\ne1\). Its normalizer equality follows because \(t\) is the unique involution in the indicated centralizer.

## 3. The other subgroups and the Hall conclusion

If \(|A|=a\) is prime and \(\Gamma_A=1\), the condition in 03 §1 holds at \(a\). Indeed the order of three modulo \(a\) divides \(f\), hence is odd, so none of the indicated exponents gives \(-1\). A value \(1\) would contradict triviality of the field stabilizer. Thus (2) follows from 12. This finishes the prime-order cases. Now every nontrivial subgroup of \(V\) has a characteristic subgroup of prime order. Its normalizer must preserve that subgroup, so lies in \(N_G(V)\) by what was just proved, and conversely \(V\) is cyclic. Its centralizer is computed inside \(H_t\) as asserted.

In fact
\[
                              (n,g r)=1.                        \tag{4}
\]
Let \(a\) be an arbitrary prime dividing \(n\). In \(N_G(V)\) a Sylow \(a\)-subgroup is \(S=V_a\rtimes\Gamma_a\) with the subscripts denoting Sylow subgroups. If \(\Gamma_a=1\), then \(S\) is Sylow in \(G\) by (2) and the normalizer condition. Otherwise put \(a^j=|\Gamma_a|\). A generator may be taken to act by the exponent \(3^{f/a^j}\). Since \(3^f\equiv1\bmod a\), the order of three modulo \(a\) already divides \(f/a^j\). By the valuation calculation of §1,
\[
             v_a(n)=v_a(3^{f/a^j}-1)+j.
\]
Thus the action on \(V_a\) is nontrivial. The derived group \(S'\) is a nontrivial characteristic subgroup of \(S\) contained in \(V\). Its normalizer in \(G\) is \(N_G(V)\) by (2), so \(S\) is again Sylow in \(G\). In both cases the full \(a\)-part of \(|G|\) is that of \(|H_t|\), and hence \(a\nmid r\). Since \(g\mid r\) by 01 (6), the second case cannot occur. This proves (4).

In particular, the nonidentity elements of \(V\) together with their products by \(t\) form a union of \(N_G(V)\)-classes disjoint from all translates by elements outside the normalizer. For a returning conjugation must normalize the subgroup generated by the odd part, because of cyclicity. This is the same disjointness as in 11 §1, now with a larger normalizer.

The auxiliary prime construction uses finite products indexed by divisors of \(f\), whose numerator and denominator before cancellation have size at most \(3^{f^2}\) each. The remaining actions and reductions use only sections of the input table, characteristic elementary layers, and the bounded field extensions of Part I.3. In particular the auxiliary prime assertion was proved within the argument.

