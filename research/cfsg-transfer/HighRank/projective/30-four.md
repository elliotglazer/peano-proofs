# Exclusion of the larger diagonal case by a normal four

## 1. The normalizer at an inner four

We complete [29](29-diagonal.md). Let \(n=(q-\epsilon)_2\ge8\). We are in the split case with \(S=\langle t\rangle\times\langle r,s\rangle\), where \(r\) has order \(n\), \(s\) is an inner reflection, and \(z=r^{n/2}\). Use \(\mathcal T=t^G,\ \mathcal Z=z^G\), which are distinct by 29 §1. Let \(K=\langle z,s\rangle\) and \(E=\langle t,K\rangle\). Thus \(K^\#\subset\mathcal Z\), \(tK\subset\mathcal T\). We call \(\mathcal T\) the marked class. Among the conclusions of 29 §2 we will use
\[
       |G|_2>2|S|,\qquad |C_G(K)|_2>8.                            \tag{1}
\]
For the second assertion, the element \(y\) there outside \(S\) centralizes \(K\) and lies in a two-group with \(E\). The last adjustment of \(r\) in that proof need not be made here. Retain \(r\) a projective rotation with \(s\) inner.

Put \(N=N_G(K)\), and \(N_0\) the subgroup acting evenly on \(K^\#\). Inside \(H=C_G(t)\) we have
\[
      |C_H(K)|_2=8,\qquad |N_H(K)|_2=16,\qquad
      {\rm Aut}_{H}(K)=S_3 .                                      \tag{2}
\]
Indeed the centralizer of \(K\) in the projective linear group is \(K\), as follows by centralizing a reflection in the dihedral involution centralizer. The inner quaternion calculation of [22 §1](22-dihedral.md) supplies a three-cycle on \(K\), and \(s r^{n/4}\) interchanges its two reflections. This last reflection is inner since \(n/4\) is even. Thus it belongs to \(\mathcal Z\). As before one lifts normalizing elements by adjustment over the odd kernel, and the odd-index extension cannot increase either two-part. A Sylow subgroup of \(N_H(K)\) through \(E\) contains an involution inducing a transposition and belonging to \(\mathcal Z\), by Sylow conjugacy in that normalizer.

We give the exact specialization of the ascent arguments of [22 §§3–4](22-dihedral.md) and [24 §§1–3](24-sylow.md). It will yield a Sylow subgroup \(P_0\) of \(N\) of order 64 with
\[
   P_0=B\rtimes\langle t,d\rangle,\quad B\simeq C_2^4,\quad
   \langle t,d\rangle\simeq C_2^2,\qquad
   B\text{ the regular binary module of that four},\qquad
   K=[B,t]=C_B(t).                                                \tag{3}
\]

First \(E\) is Sylow in \(C_{N_0}(t)\), its normalizer there supplies the three-cycle, and \(t\) is not a square, since a root would lie in \(H\) with its central direct coordinate on \(S\). For every marked \(a\) centralizing a four \(V\) disjoint from the marked class,
\[
                          |C_{C_G(a)}(V)|_2=8.                    \tag{4}
\]
In fact a Sylow subgroup of \(C_G(a)\) through a Sylow subgroup of that simultaneous centralizer is a direct product of \(\langle a\rangle\) and a dihedral group. The projection of \(V\) to that dihedral group is injective, and a four in a dihedral group of order at least eight is self-centralizing. This gives (4) including the lower bound \(\langle a,V\rangle\).

Take the ascent inside \(N_0\), as in 22 §3, to its Sylow group \(A\), which is Sylow in \(C_G(K)\). We have \(|A|>8\) by (1), and \(K\le Z(A)\). In the notation of those arguments,
\[
 \Phi=\Phi(A),\qquad A/\Phi\simeq C_2^3,\quad
 t^A=t\Phi,\quad \Phi[2]=K,\qquad A=B\langle t\rangle ,
\]
where \(B/\Phi\) is the complementary plane invariant under a lifted three-cycle. The subgroup \(\Phi\) is abelian and inverted by \(t\). To see the marked-class exclusion in \(B\), any marked \(a\) there must be outside \(\Phi\) and has centralizer in \(A\) of order eight by (4). The whole coset \(a\Phi\) thus consists of involutions. The other two nonzero cosets on the plane do as well by the three-cycle. Products show inversion on \(\Phi\) trivial, making \(B\) elementary of order sixteen and violating (4). Consequently \(B\) misses the class.

As in 22 §4, order 21 on \(A/\Phi\) is thereby excluded. The order-three action identifies with that on \(K\), and there is a lift of a transposition normalizing \(A,B\) and fixing \(t\). In detail adjust a normalizer of \(K\) into \(N_N(A)\) by \(C_G(K)\), and then adjust at \(t\) by \(A\) since the transposition preserves \(t\Phi\). Thus \(N_N(A)\cap H\) has a Sylow two-group through \(E\) of order sixteen. By (2) choose in it an involution \(d\in\mathcal Z\) acting by a transposition on \(K\). We obtain \(P_0=A\langle d\rangle\) Sylow in \(N\), with \(\langle t,d\rangle\) a four and \(B\) normal. The two cyclic factors of \(\Phi\) have equal order by the three-cycle. Conjugacy on the layers as in 22 §4 gives that every involution in \(dB\) is conjugate under \(B\) to \(d\). Hence \(B\langle d\rangle\) is an index-two subgroup of \(P_0\) missing the marked class. Transfer at \(t\) proves
\[
                           P_0\notin{\rm Syl}_2(G).               \tag{5}
\]

If \(\Phi\) has exponent above two, [24 §2, (7)](24-sylow.md) makes \(K=Z_2(P_0)[2]\) characteristic in \(P_0\). That argument uses the bijection by commutation with \(t\) from \(B/\Phi\) to \(\Phi/\Phi^2\) and the transposition on both planes, all present here. Then \(N_G(P_0)\le N\), contrary to (5) by normalizer growth. Thus \(\Phi=K\). As in 24 §3, the invariant alternating commutator on the plane vanishes, and \(B\) is abelian, either \(C_4^2\) or elementary of order sixteen. In the former case the two isomorphisms \(bK\mapsto b^2,[b,t]\) differ by a map centralizing the full symmetric action, so agree. Thus \(t\) inverts \(B\), and \(d\) swaps a basis. This makes \(B\) the unique abelian subgroup of order sixteen since each nontrivial direction has four fixed elements and the common fixed group has order two. Again \(K=B[2]\) is characteristic, impossible. In the elementary case the commuting square-zero operators \(t-1,d-1\) on \(B\) have nonzero product, since \([B,t]=K\) and \(d\) acts nontrivially there. Taking a vector on which their product is nonzero gives a regular basis as in 24 §3. This proves (3).

## 2. The normal four in a global Sylow group

Choose a Sylow subgroup \(T\) of \(G\) through \(P_0\). This choice may change the earlier Sylow subgroup through \(S\). Take a normal four \(V\) of \(T\) by the elementary argument in 22 §2. It misses the marked class, since the centralizer of a member has index at most two in \(T\), and \(|T|>2|S|\) by (1). Moreover
\[
                  V\text{ is not conjugate to }K,               \tag{6}
\]
since its normalizer contains \(T\) whereas (5) holds at \(K\).

We claim \(V\le B\). The eight \(E\) has centralizer with two-part eight by (2), so \(C_T(E)=E\). Thus \(Z(T)\le E\le P_0\) and \(Z(T)\le Z(P_0)\). The latter is the common fixed line in \(B\) by (3). Since \(V\) is normal and a two-group acting on a four has image of order at most two, \([T,V]\le Z(T)\). In particular \(V\) normalizes \(E\). Its normalizer in \(G\) must preserve \(K\), which consists of the identity and the three unmarked members of \(E\). Also \(P_0\) normalizes \(E\) by (3), so \(N_T(E)=P_0\). If \(V\) contained a member outside \(B\), that member would have commutator image of order four on \(B\) by regularity, contradicting \(|[T,V]|\le2\). This proves the claim.

Put \(T_0=C_T(V)\). The action of \(\langle t,d\rangle\) on \(V\) is nontrivial since \(Z(P_0)\) has order two. Its kernel is generated by a unique nonidentity direction \(e\), with \(V=C_B(e)\) by (3). We have \(e\ne t\) by (6), so
\[
         B\le T_0,\quad [T:T_0]=2,\quad t\notin T_0,\quad
         \ker(t-1)={\rm im}(t-1)\text{ on }B/V.                    \tag{7}
\]
The final action is the regular binary action of the quotient of the four by \(\langle e\rangle\), since \(V=[B,e]\).

## 3. The marked class in the index-two subgroup

By transfer some marked involution \(x\) belongs to \(T_0\). By (4)
\[
                 C_{T_0}(x)=V\langle x\rangle .
\]
In fact this holds for every marked member of \(T_0\), since \(V\) is central in \(T_0\) and misses that class. Also \(B\) contains no marked member, as each of its involutions centralizes the elementary sixteen whereas a Sylow group in \(H\) has two-rank three.

Set \(D=\langle B,x\rangle\), \(R=\Phi(D)\). We first show
\[
                 D/R\simeq C_2^3,\qquad x^D=xR,\qquad
                 R\ \text{abelian, inverted by }x.              \tag{8}
\]
Indeed \(x^D\subseteq xR\) and \(|x^D|=|D|/8\), so the dimension is at most three. If it were at most two, a basis selected from the generating set \(\{x\}\cup B\) would give at most two involutions generating \(D\), by the Frattini criterion. Such a group is cyclic or dihedral, impossible as it contains \(B\) of rank four. Thus equality holds, giving the coset and inversion assertions. In particular \(R\) is abelian, since inversion is an automorphism.

Now \(xR\) misses \(B\), so the image of \(B\) in \(D/R\) has rank two. Hence \(B\cap R\) has order four. Since \(x\) inverts \(R\), it centralizes \(B\cap R\), which therefore equals \(V=C_B(x)\).

We claim that \(xR\) is the only marked coset in \(D\). If another marked member occurs, (4) and the size argument of (8) give its entire coset, again inverting \(R\). This is impossible for a coset meeting \(B\). The remaining possibility is \(xbR\) with \(b\in B-V\). Then \(xb\) itself would be an involution and so \(b\) would centralize \(x\), contrary to \(C_B(x)=V\). This proves the claim. Now \(N_{T_0}(D)\) sends \(x\) into \(xR=x^D\), so every member can be adjusted by \(D\) into \(C_{T_0}(x)\le D\). The normalizer condition proves
\[
                     T_0=D,\qquad \mathcal T\cap T_0=xR.          \tag{9}
\]

## 4. The final transfer

There is no four with three marked involutions. To see this, inspect \(V\) in the centralizer of \(x\). It projects injectively to a four in the projective Sylow group by (4). If it projected to an inner four, it would be an inner four itself, since among the two lifts of each inner involution the one multiplied by \(x\) is marked. All inner fours are conjugate under the projective linear group when one ranges over Sylow groups. Indeed take the four into the displayed dihedral Sylow subgroup. It contains the half-turn and an inner reflection, and conjugation by rotations is transitive on these inner reflections. Lifting over the odd kernel and transporting \(x\) to \(t\) would contradict (6).

Thus some \(v\in V^\#\) projects to an outer involution, and \(v\) is unmarked while \(xv\) is marked by (9) and \(V\le R\). Since the outer reflections in the dihedral group are conjugate under rotations, each pair of lifts of one of them has exactly one marked member. This property holds for every inner involution as well. In a commuting pair of marked involutions through \(x\), the product is therefore unmarked. Conjugacy proves the desired assertion.

Define a homomorphism \(\lambda:T\to C_2\) detecting \(t,x\) and killing \(BR\). Indeed \(T_0/R\) is elementary by (8), with \(BR/R\) a plane and \(xR\) the complementary direction. Both are preserved by \(t\), by (7), (9) and the characteristic property of \(R\) in \(T_0\). Also \(T=T_0\rtimes\langle t\rangle\).

Every marked member of \(T_0\) is detected. If a marked involution outside \(T_0\) were missed it would have image \(txbR\) for some \(b\in B\). Squaring in \(T/R\) gives \(b^tV=bV\) since \(t\) fixes \(xR\) and \(B\cap R=V\). By (7) conjugating by a member of \(B\) removes this discrepancy. The resulting marked member \(\tau\) belongs to \(t x R\). Thus \(t\tau\in xR\) is also a marked involution. This gives the forbidden four on \(t,\tau\). Consequently \(\lambda\) detects every marked member. Its transfer to \(G\) at \(t\) is nontrivial, a contradiction.

This excludes the split case of 29, and completes the exclusion for either lift when the determinant image is even and the field projection odd.

## 5. Audit of the boundary

The normal four of §2 is chosen only after the inner-four Sylow computation. No assumption is made that the first local Sylow group remains inside this new \(T\). A tempting shortcut is to assert that \(xV\) has centralizer of order at most four in \(T_0/V\). In fact the four translates of \(x\) by \(V\) can all be conjugate, and the bound from (4) alone is eight. The proof instead works in \(\langle B,x\rangle\) before taking any quotient by \(V\), and it explicitly handles equality. A second issue is the outside reflection. Its marked status is not specified on entry. The final argument first finds a four projecting outside the inner group and determines the count among each pair of lifts from that four.

The argument uses the ascent of 01 only as specialized in 22 and 24, with (4) verified at the new parameters. The dimension tests in §§2–4 are at most four. Frattini computations, fusion, choices of larger two-groups and transfer are among the finite group operations of Part I. The small value \(n=8\) is covered since \(n/4=2\) gives the required inner transposition. For \(n=4\) it would be an outside reflection. In particular the proof does not exclude the genuine smaller case of 27.
