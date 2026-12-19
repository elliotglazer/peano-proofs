# Primitive quotients at the exceptional line

Keep [Exceptional](Exceptional.md), through §5, including the nontrivial action of \(U\) on \(A\). In particular \(X\ge Q\) is a minimal escape in a group \(H\) with \(\langle A^H\rangle\le Q\). Use the names \(R,M_0,Y,W_0,D_0,F,B_1,\bar B_1,j\) there. We assume \(r_3(X)\le3\) in the rank-three tests below. This holds if \(X\) lies in a 2-local and \(e_3\le3\), as in the [priority for the exceptional prime](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/Mf4cdcdf2e013/Definitions.lean#L22-L36). The other arguments are labelled separately.

Write
\[
        Y_*=Y/D_0,\quad W_*=W_0D_0/D_0,\qquad M_*=(M_0/R)/D_0.
\]
Thus \(M_*\) is solvable, core-free and the unique maximal proper subgroup containing \(W_*\), which is normal in \(M_*\). The group \(W_0\) embeds as \(W_*\), and \(D_0\) is central of odd order. Use \(J\) for the image of \(\bar B_1\) in \(W_*\). We have
\[
 j=r_2(J)\ge\max(s,16),\qquad
 d_F(B_1)\le \epsilon j,\qquad \epsilon=\delta/(\delta-3)<25/24 .
                                                        \tag{1}
\]
There is also a faithful binary module for \(Y\) with \(d(\bar B_1)\le\epsilon j\) by Exceptional §5. The two modules play different roles. \(F\) carries the actual \(X\)-action, including the action on the embedded centre \(A\le F\).

## 1. Independent inversions

Suppose \(Y_*\) contains an elementary group \(V_\ell\) at an odd prime \(\ell\), with \(a\) independent elements \(v_i\) whose lines are \(J\)-stable with independent sign characters. Then
\[
       a\le3\quad(\ell=3,\ r_3(X)\le3),\qquad
       2a\le\epsilon j\quad(\ell\ge5).                              \tag{2}
\]

The signs can be lifted to \(Y\). The inverse image of each cyclic line over the central kernel \(D_0\) is abelian of odd order. In additive notation take any lift of \(v_i\), multiply each of its \(\bar B_1\)-transforms by the corresponding sign, sum and divide by \(|\bar B_1|\) using the inverse modulo the exponent. The result \(z_i\) still projects to \(v_i\) and transforms by the given sign. Hence \(\ell z_i\) is both fixed and inverted, so zero. Two different \(z_i,z_{i'}\) have commutator in \(D_0\). An element inverting the first and fixing the second inverts that commutator and also fixes it. Thus the lifts generate an elementary group of rank \(a\). For \(\ell=3\) its Sylow preimage over \(R\) supplies the same rank in \(X\).

For \(\ell\ge5\), consider its weights on the faithful binary \(Y\)-module from (1), after adjoining a primitive \(\ell\)-th root of unity. Group the nonzero weights into joint orbits under the signs and scalar Frobenius. A weight supported on \(u\) of the \(z_i\) has a sign orbit of size \(2^u\). The fixed subspace for \(\bar B_1\) on its sum of weight spaces projects injectively to any one of them, so the loss is at least \(2^u-1\). There are at least two such sign orbits per joint orbit, since \(2\) modulo \(\ell\) is neither \(1\) nor \(-1\) and a nonzero coordinate detects the difference. Thus the loss is at least \(2(2^u-1)\ge2u\). The supports cover all \(a\) positions by faithfulness. Summing proves (2). No statement about the rank of a general odd-order quotient was used.

## 2. The socle and the multiple-factor test

Assume \(r_3(X)\le3\). The group \(Y_*\) has a unique minimal normal subgroup
\[
     N=N_1\times\cdots\times N_b,\qquad
     Y_*=N W_*,\qquad C_{Y_*}(N)=1,                                  \tag{3}
\]
with nonabelian simple factors permuted transitively by \(W_*\). Each \(N_i\) is a section of \(X\). Moreover \(X\) is proper in \(G\), since \(1\ne F\triangleleft X\) is a 2-group.

In fact, any minimal normal subgroup \(N\) of \(Y_*\) escapes \(M_*\) by core-freeness, so \(Y_*=N W_*\). If it is abelian, it is elementary at a prime \(\ell\) and \(N\cap M_*=1\), since the intersection is normal in both. We get \(M_*=W_*\), acting irreducibly and faithfully on \(N\). For faithfulness the kernel is normalized by \(N,W_*\), for irreducibility use minimality. We cannot have \(\ell=2\) by the fixed space of a 2-group. For odd \(\ell\), simultaneous sign characters of \(J\) on \(N\) span the full dual group by faithfulness. Taking one eigenvector for each of \(j\) independent signs contradicts (2). This excludes the solvable primitive case.

Otherwise take the conjugates of a minimal nonidentity normal subgroup of \(N\). Distinct conjugates commute and together they generate \(N\). None is abelian since otherwise all would be abelian. The centre of each is trivial by minimality, so their product is direct. Any subgroup normal in one is now normal in \(N\), proving simplicity. A second minimal normal subgroup of \(Y_*\) would centralize \(N\) and generate \(Y_*\) with \(W_*\), impossible since the action on \(N\) includes its own inner automorphisms. This proves (3) and the centralizer assertion.

Let \(S\in\mathrm{Syl}_2(Y_*)\) contain \(W_*\). It lies in \(M_*\) by maximality over \(W_*\). Put \(S_i=S\cap N_i\), a Sylow subgroup there. Write \(S(i)\) for the subgroup of \(S\) stabilizing \(N_i\) as a factor. For a proper \(S(i)\)-stable subgroup \(D_i\) of \(N_i\) containing \(S_i\), transport it by \(S\) to all factors. Then
\[
        D_i\le M_*,\qquad
        \text{if } b>1\text{ then }D_i=S_i .                        \tag{4}
\]
Indeed the product of those transports, joined with \(S\), is proper since its intersection with \(N\) is the product itself. This gives the first assertion. If \(b>1\), take \(w\in W_*\) moving \(i\) to another factor. For \(g\in D_i\) of odd order the commutator \(g^{-1}g^w\) lies in \(W_*\) by normality in \(M_*\), and has odd order by disjoint supports. Thus \(g=1\). Hence \(D_i\) is a 2-group. Tests with characteristic subgroups of \(S_i\) in particular require no knowledge of the outer automorphisms of \(N_i\).

For every \(b\) one has \(b\le3\) if \(3\) divides the simple factor order. In the central preimage of \(N\) the last derived subgroups over different factors commute. Indeed their commutators are central and perfection makes the commutator map into the central group trivial in each argument. Lift one element of order three in each factor to a 3-element in the corresponding derived group, which surjects since the factor is perfect. The lifts generate an abelian 3-group mapping onto an elementary group of rank \(b\), hence containing one of that rank. This rank lifts from \(Y\) across \(R\). Transitivity in (3) makes \(b\) a power of two, so here \(b\le2\).

## 3. A short-product bound in the local group

We no longer use \(r_3(X)\le3\). Every nonidentity element of \(M/Q\) has displacement at least \(\delta\) on \(A\). Indeed take a prime-order power. A nonidentity semilinear action on \(U\) fixes at most \(\sqrt q\) members of \(U^*\), by the ratio argument of Exceptional §3 for any nonidentity field part. A nontrivial action on \(P_0\) fixes no occurring weight. A moved cycle of length \(u\ge2\) costs at least \(u-1\ge u/2\), proving the bound here. The remaining action is by \(U\times KT\) from Exceptional (1). Every nonidentity member of \(KT\) acts freely. In the product \(uv\), \(1\ne u\in U,\ v\in KT\), take the \(N\) weights of fixed \(\tau\) and their Frobenius orbits used there. The scalar squares commute with \(v\), which acts inside the weight spaces. Diagonalize \(v\) since its order is odd. Transport an eigenvector by those scalars. At most \(q/p\) of its \(N\) translates are fixed by \(uv\), since the condition specifies the value on \(u\) of the \(U\)-weight. Include the \(d\) Frobenius translates. This gives cost at least \(d(N-q/p)\ge\delta\).

Put
\[
                         L_0=n(q-1)(p-1).
\]
This bounds the order of the image on \(E=U\times P_0\) of the complement \(B\) of Exceptional (1). Also every cyclic subgroup of \(KT\) has order at most \(2^{k/N}-1\). To see this, choose a generator of order \(a\). It fixes no vector on \(A\) by any of its nonidentity powers. Its eigenvalues all have order \(a\). On a nonzero \(U\)-weight with a fixed nonzero \(P_0\)-weight take such an eigenvector in a common splitting field. The \(N\) scalar translates have the same eigenvalue, and squaring produces \(\operatorname{ord}_a(2)\) distinct eigenvalues, each with at least \(N\) independent vectors. Thus \(k\ge N\operatorname{ord}_a(2)\), proving the bound including the trivial subgroup separately.

Let \(D\le M_*\) be cyclic of odd order \(a>1\). Suppose **each** element of \(D\) is a product of at most \(c\) conjugates in \(Y_*\) of elements of \(J\). Lifting a product to \(X\) as the corresponding product of conjugates of members of \(B_1\) gives a member of \(M_0\), since \(M_0\) is the full preimage of \(M_*\). Its displacement on \(F\), hence on \(A\), is at most \(c\epsilon j\) by the rank inequality for a product. The action on \(A\) need not coincide for different lifts. The following conclusions account for that ambiguity.

First a lift of a generator is outside \(Q\), whence
\[
                              \delta\le c\epsilon j .                  \tag{5}
\]
For an order estimate we must also allow a lift with image in \(U\times KT\). Write \(a_{p'}\) for the prime-to-\(p\) part of \(a\). Then
\[
         a_{p'}\le L_0(2^{k/N}-1),\qquad
         a_{p'}>L_0\quad\Longrightarrow\quad k\le c\epsilon j .        \tag{6}
\]
For this take a generator of the prime-to-\(p\) part and its short lift. Take a power of the lift removing the 2- and \(p\)-parts of its order. This still projects to a generator and does not increase displacement. Its image in \(M/Q\) has order divisible by \(a_{p'}\) since the image of \(Q\) in \(Y_*\) is a 2-group, while the chosen lift has odd order. On the cyclic group generated by the image in \(M/Q\), the kernel of the action on \(E\) lies in \(KT\), by the prime-to-\(p\) choice. Now use the order bound there and freeness of any nonidentity kernel element. The displacement of such a power is bounded by the displacement of the short lift. This proves (6).

There is a useful variant when \(D\) is the torus of a simple factor and **fixes another coset of \(M_*\)**. In that case \(p\nmid a\). Indeed points in the coset action correspond to members of \(A^X\) since \(N_X(A)=M_0\). By Exceptional (8) distinct members commute, so the pair stabilizer in \(X\) has order prime to \(p\) by the last paragraph of Exceptional §4. The same holds in the quotient on cosets.

## 4. Numerical consequence

For an odd cyclic \(D\) as above with \(p\nmid |D|\), **it is impossible** to have
\[
             |D|\ge2^f-1,\qquad c j\le 6(f+1),\qquad f\ge1 .          \tag{7}
\]
Indeed \(c\epsilon j<25(f+1)/4\). We check the constants to cover the smallest \(q\). Since \(p\le q^{1/3}\), \(n\le q^{1/3}\) (use \(n\le 5^{n/3}\) for \(n\ge3\)), we have
\[
            \log_2 L_0< (5/3)\log_2 q,\qquad N\ge62.
\]
If \(a>L_0\), (6) gives \(f\le1+\log_2 L_0+k/N\), \(k<25(f+1)/4\). This implies
\[
           (N-25/4)d<\tfrac{25}{4}\left(2+\tfrac53\log_2 q\right)
\]
since \(k\ge Nd\). But \(\log_2 q\le q/16\) for \(q\ge125\), and \(3((q-1)/2-25/4)\) already exceeds this last upper bound with \(q/16\) substituted, by direct linear comparison.

If \(a\le L_0\), use \(f\le\log_2(L_0+1)\le(5/3)\log_2 q\), the latter since \(L_0+1\le nq p\). Then (5) gives
\[
         \delta<\tfrac{25}{4}\left(1+\tfrac53\log_2 q\right).
\]
For \(q\ge343\) use \(\sqrt q\le q/18,\ \log_2 q\le q/32\) and \(d\ge3\), which contradict this inequality. Below 343 only \(q=125\) occurs and \(d=4\), giving \(\delta>100\) while the upper bound is less than 80. The logarithmic inequalities \(m^u\le2^m\) are checked at the indicated endpoints and then by \((1+1/m)^u\le (1-u/m)^{-1}<2\) for \(m>2u\), using the binomial expansion. In particular no asymptotic small-case exception is suppressed.

The proof uses the degree-\(d\) fields of Exceptional and finite splitting fields for odd cyclic actions of order at most the group order, as in I, Chapter 3. Quotient calculations are on bounded lists of cosets. When testing (7), the word length is a bound on products inside a known finite group and lifting is a finite choice in each factor. No infinite presentation assumption is involved.
