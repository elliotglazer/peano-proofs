# The four-label action at nine

**Theorem H4.** In the full outer case \(q=9\) of [HF](HSFours.md), row I of [33](../projective/33-fours.md) is impossible. No restriction on the odd core or on the sectional rank is needed.

## 1. The chosen field lift

Use the notation of 33 with \(s=s_0,\ d=s^b=sa,\ z=a^2,\ D=\langle s,d\rangle\) of order eight, right conjugations and \(\mathcal T=t^G\). In row I the four labels on \(E_0\) are \(tU_0\), with \(U_0=\langle z,s\rangle\). The action induced by \(N_G(E_0)\) on \(E_0\) is the symmetric group on these labels. Its translation subgroup fixes \(U_0\) and induces the identity on \(E_0/U_0\) since this action gives a linear functional invariant under \(\mathrm{GL}(U_0)\). Its displacements of the field involution \(h\) of 33 lie in \(U_0\) and constitute an equivariant endomorphism of \(U_0\). Such an endomorphism is either zero or the identity, by the point stabilizers on the three nonzero vectors. Thus exactly one of \(h,th\) is fixed by this action. Write \(v\) for that one. This is the row-I argument of [34 §1](../projective/34-descent.md), also valid for \(r=3\). Both \(v,tv\) are unlabelled. At \(E_1=E_0^b\) the corresponding fixed element is \(v^b=vz t^\omega\) by the local coordinates in 32. Retain
\[
 \begin{gathered}
     J=D\times\langle t,v\rangle,\qquad
     A_0=Z(J)=\langle z,t,v\rangle,\qquad W=\langle z,v\rangle,\\
     b^2=sd\,t^\rho,\qquad s^b=d,\quad d^b=sz,\quad t^b=t.
 \end{gathered}
\]
As in HF the coset over the determinant determines the bit \(\rho\).

Take \(P_b\) Sylow at two in \(N_G(J)\) through \(S\). Since \(t\) has orbit \(\{t,tz\}\) there by 33 §4, \(|P_b|=128\) and \(P_b\) is transitive on that orbit. The subgroup \(R\) preserving both \(E_i\) has order 64, with \(R\cap S=J\), so there is \(x\in R\) taking \(t\) to \(tz\). It fixes \(v,v^b,z\), which forces \(\omega=0\). Thus \(v^b=vz\). Since \(x\) acts on each \(U_i\) fixing \(z\), we can arrange that it centralizes \(s,d\) by multiplying by \(d,s\). Then \(x^2\in C_R(t)\cap C_R(D)=A_0\), and commutation with \(x\) gives \(x^2\in W\). We have
\[
                 Z(R)=W,\quad R'=\langle z\rangle,\quad
                 R/W=\langle s,d,t,x\rangle W/W
\]
with the last quotient elementary of rank four. The commutator form modulo \(W\) is nondegenerate, with \([s,d]=[t,x]=z\) its two nontrivial basic pairings.

## 2. Translating by a reflection

Take a Sylow subgroup at two through \(R\) in \(N_G(E_0)\). Its order is 128, since \(E_0\) is the central Sylow subgroup of \(C_G(E_0)\) by 33 and its centralizer inside \(S\). Thus \(R\) has index two there. As in [HP §2](HSPure.md), divide by the odd core of \(C_G(E_0)\) for calculations and read the resulting relations among Sylow elements in the given Sylow subgroup. The inverse image of the translation subgroup in this quotient is a normal two-group. It centralizes \(B_0=\langle z,v,s\rangle\).

In the stabilizer of \(t\) take an element \(\sigma\) of order three cycling \(z,s,zs\). Put \(f=x^\sigma,\ f'=x^{\sigma^2}\); these elements lie in the translation preimage and so in the given Sylow subgroup, with \(t^f=ts\). In this paragraph the primes on letters stand for the indicated conjugates. The lifts of the translation by \(zs\) are \(fxE_0\). We can and do arrange
\[
                              f'\equiv f x\pmod{B_0}.
\]
Indeed replacing \(x\) by \(xt\) multiplies both conjugates by \(t\), changing exactly this choice since the translation preimage centralizes \(t\) modulo \(B_0\). Moreover \(f^d\equiv f'\pmod{B_0}\). On \(E_0\), the element \(d\) induces a transposition conjugating the three-cycle to its inverse. The error term in \(\sigma d=d\sigma^{-1}\) in the normalizer quotient is in \(E_0\), which acts trivially on the translation preimage modulo \(B_0\), and \(x^d=x\).

Consequently \([d,f]\in x B_0\), because \(x^2\in W\). We get
\[
                d^f=d x s^\epsilon w,\quad w\in W,\qquad
                x^2=z^\epsilon,\quad f^2=s^\epsilon .              \tag{1}
\]
The second assertion comes by squaring the first and the third by conjugation. The congruence for \(f'\) gives \((fx)^2=(zs)^\epsilon\) as \(B_0\) is central in the translation preimage and elementary. Thus \(f,x\) commute. The element \(f\) fixes \(s,v,z\) and normalizes \(R\). Replace \(x\) by \(xw\) in the coordinates so that \(w=1\) in (1), retaining this \(f\). We no longer require the three-cycle to take the new \(x\) to \(f\).

Now \(x^b=x z^\nu v^\rho\) for a bit \(\nu\). Indeed \(b\) normalizes \(R\), and \(x^b\) has the same commutator pairings as \(x\), so differs from it by \(W\). Comparing the two actions of \(b^2\) on \(x\) fixes the \(v\)-coordinate. With \(g=f^b\), the formulas are
\[
 \begin{array}{c|ccccc}
       & t&s&d&x&W\\ \hline
 f & ts&s&d x s^\epsilon&x&\text{fixed}\\
 g & td&s d^\epsilon x z^\nu v^\rho&d&x&\text{fixed}.
 \end{array}                                                       \tag{2}
\]

## 3. Normalizer size and the normal four

Put \(N_0=N_G(R),\ I=C_{N_0}(W),\ O_R=O_{2'}(C_G(R))\). The index \([N_0:I]=2\), since \(z\) is characteristic and \(b\) interchanges \(v,vz\). As before
\[
                      C_G(R)=W\times O_R,\qquad I_{tW}=R O_R.       \tag{3}
\]
Here \(t^j\in tW\) for \(j\in I_{tW}\) implies \(t^j\in\{t,tz\}\) by the label condition. After correction by \(x\), an element fixing \(t\) normalizes \(J=C_R(t)\) and its image in \(H/O(H)\) normalizes \(D\). Its action on \(D\) preserves the two reflection parities, since normalizing \(J\) while fixing \(v\) forbids interchange of the \(E_i\) with their distinct fixed vectors. Such an action on \(D\) is inner. After correction by \(D\) the element centralizes \(J\). Now \(C_G(J)=A_0\times O(C_G(J))\), by the central Sylow complement theorem, since \(C_S(J)=A_0\) is Sylow there. The odd part normalizing \(R\) centralizes it since it fixes \(J\) and \(R/J\). This proves (3).

Thus \(\Gamma=I/(R O_R)\) acts regularly on the orbit of \(tW\). The whole \(N_0/(R O_R)\) acts faithfully on \(R/W\). Indeed for an element fixing \(tW\), correct as above to fix \(t\); if outside \(I\), its product with \(b\) fixes \(t\) in \(I\), so it acts on \(R/W\) like \(b\), which interchanges \(sW,dW\). We may apply this faithful action to the quadratic form of squares on \(R/W\), which is hyperbolic:
\[
          (s^i d^j t^k x^\ell)^2=z^{ij+k\ell+\epsilon\ell}.
\]
In the second plane replacing \(x\) by \(xt\) toggles \(\epsilon\). The form has nine nonzero singular vectors, and its isometry group has order 72. Indeed for the image of the first hyperbolic pair there are nine choices for its first vector and four singular choices pairing to one with it. The latter number follows by pairing vectors in the affine hyperplane via translation by the first vector, reversing the square. Its perpendicular plane is hyperbolic, as is seen by the total of ten zeros including zero (an anisotropic plane would give only six), leaving two choices of ordered hyperbolic basis there. Therefore \(|\Gamma|\) divides 36 and is at most nine.

If \(\epsilon=0\), the transformations \(f,g\) in (2) generate a four on \(R/W\); the orbit of \(tW\) consists of the representatives \(t,ts,td,tsdx\). Thus \(|\Gamma|=4\). If \(\epsilon=1\), the two transformations generate order six with representatives \(t,ts,td,tx,tsx,tdx\) in that orbit. This follows from (2) by applying the two matrices; they have product of order three. Thus \(|\Gamma|=6\). The two-parts of \(|N_0|\) are 512 and 256 respectively.

We show that \(N_G(W)\) contains a global Sylow two-subgroup. As in HF §3, [31 §1](../projective/31-transfer.md) puts a normal elementary four of such a Sylow subgroup inside \(S\), normal in \(S\) and containing no label. Every involution of \(S\) outside \(A_0\) has at least four conjugates, even in a diagonal coset, by conjugation by \(b\). The only choices left in \(A_0\) are \(W\) and \(\langle z,tv\rangle\). The latter is impossible, since
\[
                              |C_G(tv)|_2=64.                     \tag{4}
\]
To prove (4), \(J\langle xb\rangle=C_{P_b}(tv)\) has order 64 and is Sylow in \(N_{C_G(tv)}(J)\). Indeed \(N_G(J)\) has two-part 128, and \(b\) moves \(tv\). In this subgroup of order 64, \(J\) is characteristic. Any element outside \(J\) interchanges reflection parities on \(D\) and fixes only \(\langle z,tv\rangle\) in \(A_0\). Therefore its centralizer in \(J\) has no involutions outside this four: a reflection coordinate cannot be fixed, and all other involutions of \(J\) are in \(A_0\). No elementary sixteen can leave \(J\), while \(J\) is generated by such sixteens. The normalizer condition gives (4). A member of a normal four in a Sylow of order at least 256 has centralizer there of order at least 128, excluding \(tv\).

Take \(P_0\) Sylow in \(N_0\) through \(P_b\), inside a global Sylow \(P\) normalizing \(W\). We can calculate \(P_0\) in \(N_0/O_R\), with all the relations exact in its Sylow lift. The next steps show \(P=P_0\).

## 4. Case \(\epsilon=0\)

The quotient \(N_0/O_R\) is a two-group and is generated by the images of \(R,f,g,b\). We have \([f,g]\in R\) by §3. It centralizes \(x,s,d\) by (2), so belongs to \(B=\langle W,x\rangle\). Thus we have (2) with
\[
           f^2=g^2=1,\qquad [f,g]\in B,\qquad
           f^b=g,\quad g^b=f^{sd t^\rho}.                         \tag{5}
\]
Put \(U=\langle B,s,d,f,g\rangle\). This is normal of order 128 with center \(B\), as the commutators with \(s,d\) detect the four coordinates modulo \(B\). It is generated by the elementary groups \(\langle B,s,f\rangle,\langle B,d,g\rangle\) of rank five.

No elementary group of rank five in \(P_0\) leaves \(U\). The quotient \(P_0/U\) has order four with involution \(tU\) and possibly also \(bU,btU\) when \(\rho=0\). Each has fixed dimension two on \(B\). On \(U/B\) the fixed plane of \(tU\) is generated by the images of \(s,d\), so cannot be the image of an elementary group inside \(U\): the commutator is \(z\). For \(bU,btU\) the two coordinate planes of \(U/B\) are exchanged, with common fixed vector \(sdB\) in the resulting fixed planes. This coset has no involution lift as \((sd)^2=z\) and \(B\) is central elementary in \(U\). Consequently an elementary group with image of rank one modulo \(U\) has rank at most \(1+2+1=4\). With image of rank two it fixes only the line \(sdB\) on \(U/B\), so the elementary intersection with \(U\) lies in \(B\), giving rank at most \(2+2=4\).

Thus \(U\) and \(B\) are characteristic in \(P_0\). Given \(W\), the coset \(tU\) is specified by \(C_{P_0}(W)=U\langle t\rangle\). Its fixed plane on \(U/B\) has preimage \(U_1=B\langle s,d\rangle\). The kernel in \(C_{P_0}(W)\) on \(U_1/W\) is exactly \(R\), by (2): the two commutators with \(s,d\) modulo \(W\) detect the \(g,f\) coordinates. Hence \(N_P(P_0)\) normalizes \(R\), giving \(P=P_0\) by the Sylow property in \(N_0\) and normalizer growth.

## 5. Case \(\epsilon=1\)

The element \(h=f^g\) sends \(t\) to \(t x z\) by (2). Its coset in \(\Gamma\) is fixed by \(b\), by regularity on the orbit of \(tW\). In \(N_0/O_R\) this means \(h^b=h u\) with \(u\in R\). Comparing the images of \(t\), the right hand side can differ from \(txz\) only by \(z\), since \(R'=\langle z\rangle\). On the left \(x^b=x z^\nu v^\rho\). Thus \(\rho=0\).

Use \(h\) now for the local coset representative, adjusting by \(x\) so \(t^h=t x\). This element centralizes \(x,W\). Formula (2) gives, before adjustment by \(s,d\), \(s^h=d z^{1+\nu},\ d^h=s z^\nu\), by the same conjugation as in HP §4. Adjust by \(s,d\) to put
\[
      s^h=d,\quad d^h=sz,\quad
      h^2=xsd\,q,\quad q\in W,\qquad
      h^b=h u,\quad u\in\langle W,x,s,d\rangle.                    \tag{6}
\]
The assertion on \(h^2\) uses \(h^2\in R\) and the commutator pairings determined by the twice-applied action. The factor \(u\) centralizes \(x\) since \(b\) acts by a central shift on \(x\).

The subgroup generated by \(R,h,b\) in \(N_0/O_R\) is a Sylow subgroup. Use its lift through \(P_b\) for \(P_0\). Here \(C_{P_0}(W)=R\langle h\rangle\) has \(R/W\) as the unique elementary subgroup of order 16 in its quotient by \(W\). Indeed \(h\) induces rank-two change on this four-space since \(s,d\) are interchanged and \(t\) shifts by \(x\). An outside element centralizes there only a plane. Again \(N_P(P_0)\) normalizes \(R\) so \(P=P_0\).

## 6. A common transfer test

Run [hs_four.py](hs_four.py) with the table routines in [HF](hs_fusion.py) and the centralizer invariant of [HP](hs_pure.py). From this directory with Python and NumPy the command is

~~~text
python -B -X utf8 hs_four.py
~~~

The initial bit order is \(z,v,x,s,d,t\), followed by \(f,g,b\) in (5) and \(h,b\) in (6). Use HF §4 at each extension. For (5) run the two bits \(\rho,\nu\) and all eight choices for \([f,g]\). For (6) run the bit \(\nu\), four choices for \(q\) and 32 for \(u\). The following numbers of consistent tables result. In (5) only \(\rho=0\) occurs. In a consistent table let \(\lambda\) be the sum of the indicated bit coordinates, with values in \(\mathbf F_2\).
\[
\begin{array}{c|c|c|c}
 \epsilon &\lambda &\text{number of tables}&
                  \text{number of retained elements per table}\\ \hline
 0&t+\nu b&4&16,16,32,32\\
 1&t+s+d+\nu b&8&32\text{ in each}
\end{array}
\]
In both lists retain all involutions having centralizer order 64 in \(P\). In the first list impose also the necessary test that this centralizer have the invariant of \(S\), namely the sorted multiset over its elements of the order, centralizer size within the centralizer and number of square roots there. This is necessary for any full conjugate of \(t\), since its centralizer in \(P\) is a Sylow subgroup of its full centralizer in \(G\). The script checks \(\lambda(ij)=\lambda(i)+\lambda(j)\) on every entry and that \(\lambda\) takes value one on **every** retained element. By [31 §1](../projective/31-transfer.md), its kernel must contain a full conjugate of \(t\), a contradiction. This proves H4.

All calculations beyond the variable local normalizers use at most 512 group elements, with explicit loops over the possible extensions and direct product tests. The fixed tables and the transfer test require neither the names of finite two-groups nor a fusion classification.
