# Excluding the full translation action at nine

**Theorem HP.** In row III of [33](../projective/33-fours.md) at \(q=9\) with full outer image as in [HF](HSFours.md), the case of eight pure translations at an elementary sixteen cannot occur. Thus [HM](HSMatch.md) and [HSGlue](../transfer/HSGlue.md) settle all of row III there.

Use the notation of HF §1, in particular the nonlabel \(v\) over the field automorphism, \(W=\langle z,v\rangle\), \(d=s^b=sa\), and right conjugation. Under the hypothesis to be excluded, the action on \(E_0=\langle t,z,v,s\rangle\) comprises all translations of \(t\) by \(\langle z,v,s\rangle\), fixing the latter pointwise, and the full linear action on \(\langle z,s\rangle\), fixing \(v,t\). The same holds with \(v z,d\) for \(E_1\). We derive two small lists of Sylow tables and apply elementary transfer and HF §5. The derivation below uses only the common coordinates and the general methods of HF, independently of the order-two translation hypothesis of its main theorem.

## 1. The subgroup \(R\)

As in HF §2 take \(P_b\) Sylow in \(N_G(J)\) through \(S\). It has order 256, is transitive on \(tW\), and preserves \(W\) since this is the difference space of \(tW\). Its index-two subgroup \(R\) preserving each \(E_i\) has \(R\cap S=J\) and is still transitive there. It centralizes \(W\) by \(J'=\langle z\rangle\) and the unique nonidentity fixed vector \(v\) of the action on \(E_0\).

Take \(x,y\in R\) with \(t^x=tz,\ t^y=tv\). On each \(E_i\) their actions on the nonlabel hyperplane are induced by the linear group on \(U_i\) and preserve \(z\). Multiply by \(s,d\) as needed so that they centralize both \(s,d\), using \([s,d]=z\). Their squares and commutator lie in \(C_R(J)=\langle W,t\rangle\), the squares in \(W\) by commuting with \(x,y\) respectively. The commutator is also in \(W\) by comparing the squares of \(x\) and \(x^y\), since \((xt)^2=x^2 z\). Adjust \(x,y\) by \(t\) to obtain \([x,y]=1\). Write
\[
         B=\langle W,x,y\rangle,\qquad
         R=(B D)\rtimes\langle t\rangle,\qquad D=\langle s,d\rangle .
\]
The center and the derived group of \(R\) are both \(W\). For each \(i\in W^\#\), in the vector space \(R/W\) look at the vectors whose commutator image is contained in \(\langle i\rangle\). The subspaces, given by representatives, are
\[
 \begin{array}{c|ccc}
  i&z&v&vz\\ \hline
   &\langle s,d,x\rangle&\langle y\rangle&\langle xy\rangle .
 \end{array}                                                       \tag{1}
\]
Indeed any vector with a \(t\)-coordinate has both \(z,v\) among its commutators, and on \(BD\) the commutators with \(s,d,t\) give the displayed test. Thus \(N_0=N_G(R)\) fixes \(z\), preserves \(B\) and \(BD=C_R(B)\), and \(I=C_{N_0}(W)\) fixes \(xW,yW\).

Let \(O_R=O_{2'}(C_G(R))\). Just as in HF (4),
\[
                  C_G(R)=W\times O_R,\qquad I_{tW}=R O_R.          \tag{2}
\]
For clarity, \(C_G(J)\) is the direct product of \(\langle W,t\rangle\) with a subgroup of \(O(H)\), by projecting in \(H/O(H)\). To fix \(tW\) in \(I\), first adjust by \(R\) to fix \(t\). Then \(J=C_R(t)\) is preserved. Its projected normalizer in \(H/O(H)\) is the marked Sylow group, using \(N_L(D)=D\); fixing \(v\) cuts this to \(J\). After correction in \(J\) an odd element centralizes \(J\) and acts trivially on \(R/J\) by the displacements of \(t\), so centralizes \(R\). In particular
\[
                 \Gamma=I/(R O_R)
\]
acts freely and transitively on the orbit of \(tW\), and acts faithfully on \(R/W\). The index \([N_0:I]\) is two by (1) and \(b\).

## 2. Two signs for the squares

Take a Sylow subgroup \(P_E\) of \(N_G(E_0)\) at two containing \(R\). As in HF it has order 256 and \(R\) has index two. The centralizer of \(E_0\) is \(E_0\) times its odd core since \(E_0\) is a central Sylow there. We can therefore calculate modulo this odd core, with all equalities between elements of \(P_E\) exact. The full inverse image of the translation subgroup in this quotient is a normal two-group inside \(P_E\), containing \(x,y\).

Use a three-element of the stabilizer of \(t\) in this normalizer quotient cycling \(z,s,zs\) in that order, and let \(f\in P_E\) represent the conjugate of \(x\) by that element. Thus \(t^f=ts\), and \(f\) fixes \(B_0=\langle z,v,s\rangle\) pointwise. Modulo \(B_0\) the same three-element fixes \(y\): the translations by \(v\) form just the two cosets of \(y,yt\) modulo \(B_0\). Hence \(y^2\in\langle v\rangle\) and \([f,y]=1\). Since \(R\) is normal in \(P_E\), \(f\) normalizes \(R\) and lies in \(I\). On \(E_0\), the commutator \([d,f]\) induces translation by \(z\), so belongs to \(xE_0\), and it centralizes \(y\), giving
\[
           d^f=d x s^\epsilon w,\qquad
           w\in W,\quad\epsilon\in\{0,1\}.
\]
Squaring gives \(x^2=z^\epsilon\), whence \(f^2=s^\epsilon\) by the three-element. Also \([x,f]=1\). Indeed the second conjugate of \(x\) induces translation by \(zs\), and both it and \(xf\) centralize \(y\). Thus they coincide modulo \(B_0\). Their squares agree and are \((zs)^\epsilon=x^2 f^2\), as required. We have proved that \(f\) centralizes \(B\).

Write \(y^2=v^\eta\). By (1), \(x^b=x w_1,\ y^b=xy w_2\) with \(w_i\in W\). Comparing squares gives \(\eta=\epsilon\). Comparing the actions of \(b^2=sd t^\rho\) on \(x,y\), we have
\[
           x^b=x z^\nu v^\rho,\qquad
           y^b=xy z^\mu v^{\nu+\epsilon}.                          \tag{3}
\]
In particular multiplying \(y\) by \(v\) if necessary removes \(\mu\). Replacing \(x\) by \(xv\) interchanges the choices of \(\nu\). Put \(g=f^b\). It centralizes \(B,d\), takes \(t\) to \(td\) and sends \(s\) to \(s d^\epsilon x z^\nu v^\rho w^b\).

The involution cosets in \(tBD/W\) now give a small bound. The square of a representative with vector \(t+i s+j d+k x+l y\) is
\[
                 z^{ij+(1+\epsilon)k}v^{(1+\epsilon)l}
                 \qquad (i,j,k,l\in\mathbf F_2).                   \tag{4}
\]
All orbit computations in \(\Gamma\) can be made by the action on these vectors.

## 3. Case \(\epsilon=0\)

Absorb \(w\) into \(x\), retaining both choices for \(\nu\) and then removing \(\mu\). The four possible involution cosets from (4) are the orbit of \(tW\) already under \(f,g\). Thus \(\Gamma\) has order four, and \(N_0/O_R\) is a two-group of order 1024. Take a Sylow \(P_0\) in \(N_0\) through \(P_b\) and work in that quotient. The images of \(f,g\) still satisfy the preceding relations and can be read inside \(P_0\), where \(g=f^b\). The commutator \([f,g]\) belongs to \(R\) since \(\Gamma\) is abelian. It centralizes \(B,s,d\), by the displayed actions and centralization of \(B\), so belongs to \(B\). We thus have all of
\[
 \begin{array}{c}
    x^2=y^2=f^2=g^2=1,\qquad
    d^f=d x,\quad s^g=s x z^\nu v^\rho,\quad
    [f,g]\in B,\qquad g^b=f^{sd t^\rho}.
 \end{array}                                                       \tag{5}
\]

We verify that \(P_0\) is Sylow in \(G\). As in HF §3, use [31 §1](../projective/31-transfer.md) and the normal-four test in \(S\) to put \(P_0\) inside a global Sylow \(P\) normalizing \(W\). Consider
\[
                       U=\langle B,s,d,f,g\rangle .
\]
This is a normal subgroup of \(P_0\) of order 256 with center \(B\), and \(U/B\) is elementary. Indeed \(B\) is centralized here, and taking commutators with \(s,d\) forces the four coordinates of a central vector to vanish by (5). The two groups \(\langle B,s,f\rangle,\langle B,d,g\rangle\) are elementary of rank six and generate \(U\). No elementary group of that rank inside \(P_0\) leaves \(U\). For this check \(P_0/U\) has order four. On \(B\) and on \(U/B\) each nonidentity involution of this quotient has fixed dimension two. For \(tU\) this follows from (1) and the shifts \(f\mapsto fs,\ g\mapsto gd\). If the quotient is not cyclic then \(\rho=0\); \(b\) and \(bt\) exchange the two coordinate planes of \(U/B\) and have rank-two change on \(B\) by (3). The common fixed space of \(t,b\) on \(U/B\) is just the line of \(sd\). Thus if the image of an elementary group has rank one the total rank is at most \(1+2+2\), and with image of rank two at most \(2+2+1\). This makes \(U,B\) characteristic in \(P_0\).

Now \(C_{P_0}(W)=U\langle t\rangle\) specifies the coset \(tU\) intrinsically given \(W\). Its fixed space on \(U/B\) has inverse image \(U_1=B\langle s,d\rangle\). Within \(C_{P_0}(W)\) the kernel on \(U_1/W\) is exactly \(R\). Indeed \(R\) acts trivially there, while the commutators of \(f,g\) with \(d,s\) detect their coordinates by (5). Every element of \(N_P(P_0)\) therefore normalizes \(R\), so belongs to \(P_0\) by its Sylow property in \(N_0\). This gives \(P=P_0\) by normalizer growth.

## 4. Case \(\epsilon=1\)

Normalize \(\mu=\nu=0\) in (3), leaving \(w\in W\). On \(R/W\), \(f\) sends \(t\) to \(t+s\), \(d\) to \(d+s+x\) and fixes the other basis elements. The action of \(g\) interchanges \(s,d\) in this formula. They generate a group of order six with orbit
\[
                   t,\ t+s,\ t+d,\ t+s+x,\ t+d+x,\ t+x .
\]
Indeed \(f,g\) induce two generating transvections on \(BD/B\), and their product has cube one on \(R/W\) by the two formulas. By (4), \(|\Gamma|\) is six or twelve. In the second case its kernel on \(BD/B\) has order two, commutes with \(f,g\) modulo \(R O_R\), and is preserved by \(b\). The nontrivial kernel element sends \(tW\) into \(tB/W\), since any shift of \(t\) modulo \(B\) would be fixed by both transvections on \(BD/B\). As \(b\) fixes \(t\), the new coset is fixed by \(b\), leaving only \(t+x\) by (3). But \(f^g\) already has that effect and acts nontrivially on \(BD/B\), contradicting regularity from (2). Hence \(\Gamma\) has order six.

The coset of \(f^g\) in \(\Gamma\) is fixed by \(b\) as it is characterized by taking \(t\) to \(t+x\) modulo \(W\). Use an element \(h\) of this coset in \(N_0/O_R\), reusing the letter \(h\) locally. It centralizes \(B\). Adjust by \(B\) to give \(t^h=t x\); the two commutators with \(t\) span \(W\). Further adjustments by \(s,d\) give
\[
                   s^h=d v^\rho,\qquad d^h=s z v^\rho .
\]
To check the \(v\)-coordinates, put \(w'=v^\rho w^b\). Then \(d^f=d s x w,\ s^g=s d x w'\). Hence \(s^{f^g}=d z w w',\ d^{f^g}=s w w'\), using \(x^2=z,\ g^2=d\). Their shifts have \(v\)-coordinate \(\rho\), as asserted.

By (2), \(h^2\in R\). Applying this action twice forces
\[
                 h^2=xsd\,q,\quad q\in W,\qquad
                 h^b=h u,\quad u\in BD .                         \tag{6}
\]
Indeed \(h^2\) centralizes \(B\), and its commutators with \(t,s,d\) are all \(z\). For the second assertion \(b\) preserves the coset and \(h^b\) also centralizes \(B\).

The subgroup \(P_0=\langle R,h,b\rangle\) in \(N_0/O_R\) thus has order 512, the full two-part there. Read it as the isomorphic Sylow lift in \(N_0\) containing \(P_b\) and extend to a Sylow \(P\) normalizing \(W\) as in §3. Here \(C_{P_0}(W)=R\langle h\rangle\). In its quotient by \(W\), \(R/W\) is the unique elementary subgroup of order 32. An outside element induces a rank-two change on \(R/W\), since \(t\) is shifted by \(x\) and \(s,d\) are exchanged. Thus an elementary subgroup containing it has intersection dimension at most three in \(R/W\). Again \(N_P(P_0)\) normalizes \(R\), so \(P=P_0\).

## 5. Transfer and fusion on the two lists

Run [hs_pure.py](hs_pure.py) in this directory with NumPy and the HF routines.

~~~text
python -B -X utf8 hs_pure.py
~~~

The bit order of the initial subgroup of order 128, least significant first, is
\[
                            z,v,x,y,s,d,t .
\]
Adjoin \(f,g,b\) for (5) and \(h,b\) for (6). The script calls the same extension tests as HF §4. In (5) set \(r=\rho\), loop over \(r,\nu\in\{0,1\}\) and the sixteen possibilities for \([f,g]\). In (6) loop over \(r\), the four \(q\) and the 64 possibilities for \(u\). Each list has eight consistent tables.

For each table let a possible *full* conjugate of \(t\) have centralizer size 64 in \(P\), the same square-root count in \(P\) as \(t\), and the following centralizer invariant identical to that at \(t\). Take the sorted multiset over members of its centralizer of their order, centralizer size there and square-root count there. These tests are necessary since a full conjugate has a Sylow centralizer there and every square root centralizes its square. Retain as possible *partial* conjugates every involution in \(P\) of smaller centralizer size.

* When \(\rho=1\), in all eight tables of this kind, the top bit is zero on all possible conjugates and one on every square root of such an element. The top bit is a homomorphism to \(C_2\) by construction. Transfer at \(bs\), of order four with square \(t\), now gives a contradiction. Every fixed coset contributes one and cycles of length two or four contribute zero. The number of fixed cosets is odd.
* When \(\rho=0\), by [31 §1](../projective/31-transfer.md) select an odd number of the possible full \(P\)-classes including the class of \(t\), with product of their representatives trivial modulo \(\Phi(P)\). No selection is possible in the four tables from (5), or two of the tables from (6).
* In the two remaining tables the full representatives are forced to be \(64,272,336\); the possible partial representatives are \(80,208,216\). Of the latter \(80=ts\) must occur. Try both choices at the other two positions. Equality of the numbers of labelled involutions commuting with the three full representatives forces all three partial classes to occur. The tables have \((\rho,q,u)=(0,0,0),(0,0,1)\), with integer index 0 representing the identity. They are isomorphic by changing \(h\) to \(hv\); the full table check fixes the markings of \(t,z,s\).

For the table \((0,0,0)\), label the six classes above and use the unique involution power for labels on higher orders, as in HF. The **listcentr** and **survivors** tests in HF §5 produce 1083 centric representatives before filtering and the following counts afterward.

| Order | Contain a label | No label |
|---|---:|---:|
| 512 | 1 | 0 |
| 256 | 3 | 0 |
| 128 | 0 | 1 |
| 16 | 0 | 4 |

For every retained group containing a label the script checks that its center is exactly \(\langle z\rangle\). This property passes to all \(P\)-conjugates. Every fusion step on a subgroup containing a label must therefore fix \(z\) if it is present: the next domain has to contain a label again. But \(N_H(E_0)\) induces the full linear group on \(\langle z,s\rangle\) fixing \(t\). A conjugation of \(\langle t,z\rangle\) fixing \(t\) and sending \(z\) to \(s\) contradicts HF §5. This completes the exclusion.

The finite expression of all tests has the same bounds as in HF with table size now at most 1024, and the subgroup filtering uses only the one surviving table of order 512. The only use of transfer at order four is the explicit cycle parity above.
