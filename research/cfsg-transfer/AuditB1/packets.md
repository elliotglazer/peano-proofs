# The packet transfer and its four applications

Audit of the Odd Order draft at 8bffd3de7355b9ddd648d8314d96cf7785d97703. Line numbers refer to that draft. These are proposed paper arguments only.

**Verdict.** The proposed transfer works, including for the mixed classes in Chapter 7. In fact the whole of Chapter 7 can take \(P=Y,\ T_*=T\). The distinction \(n\mid q^2-1\) matters later for orienting the free characters. It is unnecessary for constructing the map. The strongest input for this shortening is the clause \(C_G(x)\le R\) for the auxiliary maximal subgroup \(R\) in c05:packets, lines 1273–1275. The weaker assertion \(J_x\le D_R\) by itself would leave an extra step.

## 1. A single transfer

Let \(M\le G\) be finite, \(R\subseteq\Pi\subseteq\pi(M)\), and \(\mathcal D\subseteq M\) an \(M\)-invariant set of \(\Pi\)-elements. Suppose

1. every \(x\in\mathcal D\) has order divisible by a prime of \(R\), and each element of \(G\) of prime order in \(R\) is conjugate into \(\mathcal D\),
2. \(x^G\cap M=x^M\) for every \(x\in\mathcal D\),
3. \(C_G(x)=J_x\rtimes C_M(x)\) on \(\mathcal D\), with \(J_x\) a normal \(\Pi'\)-subgroup and \(C_M(x)\) a \(\Pi\)-group.

Use the common cyclotomic field of c03:transfer. Write \(z_\Pi\) for the \(\Pi\)-part of \(z\) in its cyclic subgroup. On functions supported on \(\mathcal D\), put
\[
 \Omega=\{z\in G:z_\Pi\sim_G x\in\mathcal D\},\qquad
 (\tau f)(z)=f(x)\quad(z\in\Omega)
\]
and extend by zero. Hypothesis 2 gives independence of the choice. This is a linear map on class functions and commutes with pointwise changes of the cyclotomic root, including conjugation of values.

### Fibers, averages and the scalar product

The quotient \(C_G(x)/J_x\) is a \(\Pi\)-group, so \(J_x\) consists of *all* \(\Pi'\)-elements of \(C_G(x)\). In particular \(J_x=O_{\Pi'}(C_G(x))\) and conjugation transports these subgroups. The fiber \(z_\Pi=x\) is exactly \(xJ_x\), since the remaining factor centralizes \(x\). Over an \(M\)-class there are \([G:C_G(x)]\) disjoint such fibers, one for each conjugate of \(x\). The contribution to normalized counting is
\[
 \frac{[G:C_G(x)]|J_x|}{|G|}=\frac1{|C_M(x)|}.
\]
It follows that \(|\Omega|/|G|=|\mathcal D|/|M|\). This weight calculation also applies to any union of \(M\)-classes inside \(\mathcal D\), whether or not the smaller support satisfies hypothesis 1.

For any class function \(\psi\) of \(G\), define
\[
 (\rho\psi)(x)=\frac1{|J_x|}\sum_{v\in J_x}\psi(xv)
 \qquad(x\in\mathcal D)
\]
and extend by zero to \(M\). The same count gives
\[
 [\psi,\tau f]_G=[\rho\psi,f]_M,\quad
 \rho\tau f=f,\quad
 [\tau f,\tau h]_G=[f,h]_M,\quad
 [\tau f,1_G]_G=[f,1_M]_M.
\]
For the last equality use \(\rho1_G=1_{\mathcal D}\), taking the conjugate of the first pairing if necessary. The normalization of the restricted norm in c09:variance uses the denominator \(|G|\). If \(\mathcal L(t)\) denotes the normalized trace of \(t\bar t\), then
\[
 \|\psi\|^2_{G,\Omega}
 =\|\rho\psi\|^2_M+
 \sum_{x\in\mathcal D/M}\frac{1}{|C_M(x)|\,|J_x|}
 \sum_{v\in J_x}\mathcal L\bigl(\psi(xv)-(\rho\psi)(x)\bigr).
\]
Here \(\mathcal D/M\) means a set of \(M\)-class representatives. The cross terms vanish before taking the trace because the deviations on each fiber sum to zero. For virtual \(\psi\), each average belongs to the ring of integers used in c03:restriction, by the fixed-vector projection in \(C_G(x)\). There is no general claim that the zero-extended \(\rho\psi\) is virtual. For instance, for \(M=G=C_3,\ R=\Pi=\{3\},\ \mathcal D=G^\#\), the principal character is sent by \(\rho\) to a function of principal coefficient \(2/3\).

### Virtuality

Take a nilpotent subgroup \(V\le G\). If \(\pi(V)\cap R=\varnothing\), the restriction of \(\tau f\) is zero. Otherwise take \(r\in\pi(V)\cap R\) and a central element of \(V\) of order \(r\), available from the direct Sylow product and the class equation. Conjugate it to \(y\in\mathcal D\), so \(V\le C_G(y)\) in this position. Write
\[
                  V=V_\Pi\times V_{\Pi'}.
\]
The subgroup \(V_\Pi\) is solvable of order prime to \(|J_y|\). Apply the last assertion of c02:complement to the given complement \(C_M(y)\) in \(C_G(y)\), obtaining, after a further conjugation within this centralizer, \(V_\Pi\le C_M(y)\). This requires no solvability assumption on \(C_G(y)\), \(G\) or \(J_y\).

For every \(v\in V\), the projection to the first factor is \(v_\Pi\in M\). If it is \(G\)-conjugate to an element of \(\mathcal D\), hypothesis 2 puts it in the very same \(M\)-class. Thus on this conjugate of \(V\),
\[
                   (\tau f)(v)=f(v_\Pi).
\]
This is the inflation of the restriction to \(V_\Pi\). The initial conjugation only transports characters by an isomorphism. Now c03:restriction and c03:brauer prove virtuality for virtual \(f\). In particular, the central element is chosen only once per nilpotent test group. The entire factor \(V_\Pi\) must be retained.

Taking \(V=\langle z\rangle\) also proves that whenever \(o(z)\) has an \(R\)-prime, \(z_\Pi\) is conjugate into \(M\). If \(\mathcal D\) consists of *all* \(\Pi\)-elements of \(M\) whose order has an \(R\)-prime, \(\Omega\) therefore consists of all elements of \(G\) with an \(R\)-prime. This conclusion needs the extra order condition. For \(M=G=C_6,\ R=\{2\},\ \Pi=\{2,3\}\) and \(\mathcal D\) the unique involution, all three hypotheses hold but elements of order six are outside \(\Omega\).

The statement about changes of roots is pointwise on coefficients. If one also uses the operation \(f(x)\mapsto f(x^{-1})\) on arbitrary class functions, specify inverse-stability of \(\mathcal D\). It holds in every application below. The hypotheses and all maps use finite sets, cyclic powering, class representatives and rational averaging over lists of length at most \(|G|\). The two maps may be specified on class indicators exactly as in c03:transfer.

## 2. Chapter 7 with one subgroup throughout

Use c06:configuration with \(V=1\). In particular \(D_T=Y\), so \(\sigma_T=\pi(Y)\), and \(Q=Y_q\) is a nonabelian Sylow subgroup of \(G\) because \(1\ne B\le Q'\). We have \(|S|_q=q\), \(A\le X\) and \(\pi(A)\subseteq\sigma_S\) by c06:sylow. The elementary complement observation in Chapter 7, lines 183–192, should be retained. It is used again on a quotient in lines 635–640.

### Centralizers on the whole of \(Y^\#\)

For \(x\in Y^\#\) take
\[
                 C_G(x)=I_x\rtimes C_T(x)
\]
from c05:packets. Here \(I_x\) is of \(\pi(Y)'\)-order. If \(I_x\ne1\), that same proposition places \(C_G(x)\) in a maximal \(R_0\) not conjugate to \(T\), with \(I_x\le D_{R_0}\). We claim \(R_0\) cannot be conjugate to \(S\). Indeed
\[
                 C_Q(x)=C_Q(x_q),\qquad |C_Q(x_q)|\ge q^2.
\]
The first equality follows from the Sylow product of \(Y\). If \(x_q\) is central, the centralizer is \(Q\). Otherwise \(\langle x_q\rangle Z(Q)\) is a proper extension of \(Z(Q)\) inside that centralizer. This proves the bound and the claim since \(|S|_q=q\). By c05:separation, \(\sigma_{R_0}\) is disjoint from \(\sigma_S\), so \(I_x\) has order prime to \(n=|A|\) too. Consequently \(I_x\) is a normal \(\pi(T)'\)-subgroup of \(C_G(x)\) for every \(x\in Y^\#\).

### Mixed classes and support

Put \(P=Y,\ T_*=T\) and take
\[
 M=T,\qquad R=\pi(Y),\qquad \Pi=\pi(T),\qquad
 \mathcal D=Y^\#\ \cup\ W_0^T.
\]
Every element of \(T\setminus Y\) is \(Y\)-conjugate to \(ba\) with \(a\in A^\#,\ b\in B\). Indeed the part on primes dividing \(n\) projects to \(a\) and is conjugate into \(A\) by c02:complement. Its commuting remaining part then lies in \(C_Y(a)=B\). Hence \(\mathcal D\) is exactly the set of elements of \(T\) with an \(R\)-prime in their order. Prime-order containment and fusion on \(Y\) follow from c05:separation. A conjugate in \(T\) of \(x\in Y^\#\) has to lie in \(Y\) by the normal Hall property. A conjugate in \(T\) of \(w\in W_0\) still has order divisible by \(q\) and a prime of \(n\). It is therefore \(T\)-conjugate into \(W_0\). The returning conjugator argument of Chapter 7, lines 54–61, gives equality with \(w\) after this conjugation and gives \(C_G(w)=C_T(w)=W\). Take \(I_w=1\). This verifies all three hypotheses of §1, including full fusion into \(T\).

The support for the transfer as a whole is the **disjoint union**
\[
    \Omega\ \sqcup\ \mathcal W,\qquad
    \Omega=\bigcup_{x\in Y^\#}(xI_x)^G,\qquad
    \mathcal W=W_0^G .
\]
The notation \(\Omega\) in Chapter 7 must continue to mean only the first part. Their \(\Pi\)-parts lie in disjoint classes, and separate counting yields
\[
                      \frac{|\Omega|}{g}
                    = \frac{|Y|-1}{n|Y|}<\frac1n .
\]
If a member of \((xI_x)^G\) lay in \(\mathcal F\), its \(\Pi\)-part would be a nonidentity power in the same conjugate of \(F\), contradicting \(\mathcal Y\cap\mathcal F=\varnothing\) in lines 49–54. Also \(\mathcal W\cap\mathcal F=\varnothing\) by the prime \(q\). This supplies the entire supported extension needed at lines 708–761. The functions induced from degree-zero functions on \(Y\) before applying \(\tau\) vanish off \(Y^\#\), so their images vanish off the smaller \(\Omega\).

### Shortening the trivial-intersection argument

Assume now \(n\nmid q^2-1\). Every nonzero elementary abelian \(q\)-section admitting a free action of \(A\) off zero has dimension at least three. The eigenvalues of a generator have order \(n\), and in dimensions at most two lie in the field of \(q^2\) elements by c03:linear and c03:finite.

Let \(u\in Y\) have prime order. For \(o(u)\ne q\), \(C_Q(u)=Q\) is nonabelian. For \(o(u)=q\), we prove \(C_Q(u)\) is nonabelian or contains a plane extended to rank three. Put \(Z=Z(Q)\). If \([Z,A]\ne1\), its elements killed by \(q\) give a free elementary abelian section of dimension at least three in the centralizer, using \(Z=C_Z(A)\times[Z,A]\) and \(C_Z(a)=Z\cap B\) for all \(a\ne1\) in \(A\). Otherwise \(Z=B\). The subgroup \(V_0\) killed by \(q\) in \(Z(Q/Z)\) is nonzero and free off zero under \(A\) by c02:fixed, since \(C_Q(a)=B=Z\). For \(yZ\in V_0\) the map
\[
                    yZ\longmapsto [y,u]\in Z
\]
is a homomorphism, as the displayed commutators are central. Its kernel has preimage in \(Q\) of order at least \(q^3\), contained in \(C_Q(u)\). This preimage has exponent \(q\). In fact the map \(yZ\mapsto y^q\in Z\) on \(V_0\) is well-defined, additive by the class two power formula for odd \(q\), and \(A\)-equivariant. It is zero because \(A\) fixes \(Z\) pointwise while \([V_0,A]=V_0\). Hence if the centralizer is abelian it contains an elementary abelian subgroup of rank at least three.

If \(I_u\ne1\), the maximal \(R_0\) above is conjugate to neither \(T\) nor \(S\) and is therefore ordinary. But \(C_Q(u)\le R_0\), impossible by the ordinary Sylow assertion of c06:sylow. Thus \(C_G(u)\le T\) for every such \(u\). Any conjugator returning a member of \(Y^\#\) to \(Y^\#\) returns a power of prime order. Its action on that power is realized by a member of \(T\) by c05:separation. Dividing out that member leaves an element of the centralizer in \(T\). This proves trivial intersections for \(Y^\#\) outside \(T\), hence for \(Q^\#\) as \(Q\) is characteristic in \(Y\).

In this case every \(I_x\) is trivial, since \(C_G(x)\le C_G(u)\le T\) for a prime-order power \(u\) of \(x\). Every returning conjugator on \(\mathcal D\) lies in \(T\), using the mixed argument above and the disjointness by orders. Thus \(\tau\) coincides on this support with ordinary induction. This proves exactly the extra assertion needed at lines 716–717 and 932–936.

### Compatibility with what follows

The quotient \(Y\to Q\to Q_0\) at lines 681 and 893 is \(A\)-equivariant by the characteristic Sylow factors. Conjugation on \(B\) by \(Y\) factors through \(Q\). The proof of c07:quotient already handles \(P\ne Q\) independently of divisibility at lines 901–907. When \(P=Q\), the whole of \(Y\) now equals \(Q\). The case \(n\mid q^2-1\) still ends at lines 909–927. The remaining central class product, the adjunctions at lines 984–999 and 1123–1137 and the induction of individual orbits use only \(Y=Q,\ n\nmid q^2-1\), where the preceding proof provides trivial intersections. The argument on the other side of the pair uses disjointness from \(\mathcal F\) at line 1370 and the smaller support bound at lines 1574–1585. Both were verified separately above.

With this change the product-from-fusion lemma c07:fusionproduct and the full argument with \(T_1\) can be dropped. Retain the complement observation with a named reference for lines 635–640, and update the arithmetic paragraph at line 1599 if the largest-intersection argument is removed. The centralizer argument and the transfer do not assume any result from Chapters 8–11.

## 3. The originally proposed \(P=Q\) test also works

If retaining the two choices of \(P\), the following independently checks the smaller choice. Take
\[
  M=T_1=Q\rtimes A,\quad R=\{q\},\quad \Pi=\pi(T_1),
  \qquad \mathcal D=Q^\#\cup W_0^{T_1}.
\]
Every \(q\)-element of \(G\) is conjugate into \(Q\). Fusion on \(Q\) is realized by \(T\) by c05:separation, hence by \(T_1\), since the other Sylow factors of \(Y\) centralize \(Q\). A conjugate of such an element in \(T_1\) lies in \(Q\). The same argument with \(T_1\) in place of \(T\) on the mixed classes works, since \(C_Q(a)=B\). In particular \(\mathcal D\) is all elements of \(T_1\) whose order is divisible by \(q\).

In the original proof, c07:centralizers gives the desired normal \(\Pi'\)-subgroup for \(x\) conjugate into \(B\), since fusion by \(T_1\) and the trivial action of \(A\) on \(B\) allow \(Q\)-conjugacy. For the remaining \(x\in Q^\#\), suppose a prime \(r\mid n\) divides \(|C_G(x)|\). Conjugate a commuting element of order \(r\) into the global Sylow \(X_r\) by c06:sylow. Its centralizer is contained in \(S\) by the trivial intersections of \(F^\#\) in c06:ti. Hence \(x\) is conjugate into \(S\), where \(B\) is Sylow at \(q\). This is a contradiction. The proposed extra exclusion is therefore sound.

Alternatively take \(I_x\) from §2 and \(Y_0\) the product of the Sylow factors of \(Y\) away from \(q\). Under the projection \(C_G(x)\to C_T(x)\) along \(I_x\), the preimage of \(Y_0\) is normal since \(Y_0\triangleleft T\) and \(Y_0\le C_T(x)\). It has \(\pi(T_1)'\)-order, and
\[
                   C_T(x)=Y_0\rtimes C_{T_1}(x)
\]
because \(Y_0\) centralizes \(Q\). This gives the required split directly, without identifying the new kernel as the \(q'\)-core.

In either proof the resulting total support consists of all elements of \(G\) whose orders are divisible by \(q\), while the part called \(\Omega\) in the chapter excludes \(\mathcal W\). Apply §1 to obtain the weight \((|Q|-1)/(n|Q|)\) for that smaller support.

## 4. Chapter 8, the diagonal exception

In c08:diagonal the stated Sylow normalizer condition forces \(D_S=PU\) by c06:configuration and the original Hall decomposition, as in lines 802–813. Use
\[
  M=S,\qquad R=\pi(U),\qquad \Pi=\pi(S),\qquad
                    \mathcal D=PU\setminus P .
\]
The projection to \(U\rtimes B\) shows that the elements in \(\mathcal D\) are exactly those of \(S\) with an \(R\)-prime in their order. Outside \(PU\) the image is conjugate to an element of \(B^\#\) of order three, so the only possible primes are \(3,p\). Containment and fusion follow from c05:separation on \(PU\), with full closure in \(S\) by this order description.

The group \(J_x\) in c05:packets has \(\pi(PU)'\)-order. If \(3\mid |J_x|\), then \(J_x\le D_{R_0}\) and \(x\in R_0\) for a maximal \(R_0\) with \(3\in\sigma_{R_0}\). Hence \(R_0\) is conjugate to \(T\), since \(3\in\sigma_T\) by c06:sylow. But
\[
                  |T|=3^p p(3^p-1)/2
\]
is coprime to \(a=(p-1)/2\). Indeed \(p\equiv11\bmod12\) gives \((a,3p)=1\). Every prime divisor \(s\) of \((3^p-1)/2\) is odd since \(p\) is odd. The order of \(3\bmod s\) divides \(p\) and cannot equal one, since \(s\nmid 2\). Thus \(2p\mid s-1\), so \(s>a\). This contradicts \(x\in R_0\) and the prime of \(a\) in its order. This proof of the remaining prime exclusion avoids invoking c10:ti. The original exclusion by conjugating an element of order three into \(Q\) also works.

By §1 the support is all elements of \(G\) with a prime of \(a\) in their order. It has density \((u-1)/(qu)\) and misses \(\mathcal F,\mathcal K,\mathcal W\) by their orders. The induced functions \(Z_i\) at lines 853–859 vanish on \(P\) because \(\lambda_i\) is inflated from \(PU/P\), and outside \(PU\) by normality. Thus they meet the support requirement. No later exclusion of ordinary subgroups is being used.

## 5. Chapter 9, two different choices of \(\Pi\)

Return to the notation of c09:intersection. Here \(K=D_M,\ L=D_N,\ M=K\rtimes D,\ N=L\rtimes E\). The subgroups \(M,N\) are nonconjugate, \(\pi(K)\cap\pi(L)=\varnothing,\ \pi(D)=\pi(L)\), and \(N\) is split Frobenius with cyclic external Sylows. Apply §1 as follows.

| Ambient subgroup | Local support | \(R\) | \(\Pi\) |
|---|---|---|---|
| \(N\) | \(L^\#\) | \(\pi(L)\) | \(\pi(L)\) |
| \(M\) | \(K^\#\) | \(\pi(K)\) | \(\pi(M)\) |

Containment and fusion follow from c05:separation. In each row a conjugate of a supported element lying in the ambient subgroup has to lie in its normal Hall subgroup, by projecting to the complementary quotient. Thus fusion has the full form required in §1.

For \(b\in L^\#\), c05:packets gives the required normal subgroup, and \(C_N(b)=C_L(b)\) by c02:frobenius. This checks that the complement in the centralizer has order on \(\Pi\), despite \(\Pi\ne\pi(N)\). For \(a\in K^\#\), the corresponding subgroup \(J_a\) from c05:packets has \(\pi(K)'\)-order. If nontrivial, it lies in \(D_{R_0}\) for a maximal \(R_0\) not conjugate to \(M\), with \(\tau_2(R_0)\ne\varnothing\). The cyclic external Sylows of \(N\) give \(\tau_2(N)=\varnothing\), so \(R_0\) is not conjugate to \(N\) either. Separation excludes the primes of \(\pi(D)=\sigma_N\) from \(J_a\), proving it has \(\pi(M)'\)-order. These are precisely the two centralizer formulas c09:Lpacket and c09:Kpacket.

The set \(\Omega_N\) consists of the elements whose orders have a prime of \(\pi(L)\), since \(L\) contains every \(\pi(L)\)-element of \(N\). The set \(\Omega_M\) consists of the elements with a prime of \(\pi(K)\) and **no** prime of \(\pi(D)\) in their orders. For the reverse inclusion of the second assertion, the \(\pi(M)\)-part of such an element is a nontrivial \(\sigma_M\)-element and can be conjugated into \(K\) by c05:separation. Thus the supports are disjoint. One must keep the larger choice \(\Pi=\pi(M)\) in the second row, including in the nilpotent test.

Section 1 gives precisely c09:map and c09:variance. For c09:linevalues at lines 741–750, use c05:separation to realize the fusion of powers of \(x\) in \(N\). The identification \(J_{x^j}=C_K(x)\) survives unchanged, since its definition in the first row selects exactly the \(\pi(L)'\)-elements of \(C_G(x^j)\le M\). For deletion of the redundant proof at lines 266–420 and the associated arithmetic references see also the end of 09.md in this directory.

## 6. Boundary of the transfer

The local factors in c05:packets are initially normal \(\sigma_M'\)-subgroups. The general theorem uses a normal \(\Pi'\)-subgroup *and* a complement of \(\Pi\)-order. Passing silently from \(\sigma_M\) to \(\pi(M)\) would lose this distinction. In the applications above, the exclusion comes respectively from the size of \(C_Q(x)\) and prime separation, the order of the other maximal subgroup, Frobenius centralizers, and the cyclic external Sylows of \(N\). Neither the nilpotent test nor the counting argument supplies these local exclusions.
