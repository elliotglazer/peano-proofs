# The field translate lemma with an odd Frattini kernel

We extend [B6 FieldTranslate](../../B6/FieldTranslate.md), keeping its notation and its conventions of right conjugation. The change is needed when the binary action of a minimal parabolic sees only a quotient of its odd kernel. In particular a Borel preimage need no longer normalize the chosen Sylow subgroup.

## 1. Statement

Let \(H\) be finite, \(Q=O_2(H)\), \(B\in\operatorname{Syl}_2(H)\). Let
\[
     \pi:H/Q\longrightarrow\mathrm{SL}_2(F),\qquad |F|=q=2^n>2
\]
be surjective with odd kernel \(R\le\Phi(H/Q)\), where \(\Phi\) denotes the Frattini subgroup. Identify \(B/Q\) with the translations under \(\pi\). Let \(X\le Z(Q)\) be elementary abelian and normal in \(H\), and put \(Z=C_X(H)\). Suppose \(X/Z\) is the natural module via \(\pi\), and assume conditions 1–3 of FieldTranslate §1. In detail,

* \(K=\Omega_1 Z(B)=C_X(B)\) is the entire preimage of the translation-fixed line and is the fixed subgroup in \(X\) for each nonidentity translation individually.
* Some elementary abelian subgroup of largest order in \(B\) lies outside \(Q\), and every such subgroup outside \(Q\) projects onto \(B/Q\).
* No nonidentity characteristic subgroup of \(B\) is normal in \(H\).

**Theorem.** There is an automorphism \(\alpha\) of \(B\) with \(X^\alpha\nleq Q\). For \(L=H^{(\infty)}\) we have
\[
             H=LQ,\qquad [Q,L]=[X,L]\le X .
\]
If \(C_H(Q)\le Q\), then \(R=1\).

We give the full change in the proof of FieldTranslate. In particular, neither covering the group by cosets having involution representatives nor lifting a Weyl element which normalizes the other copies of \(Q\) will be needed.

## 2. Generation and the first transport

Write \(D=D(B)\) for the join of largest elementary subgroups and \(E=D(Q)\). Any subgroup \(F_0\le H\) containing \(D\) and mapping onto \(\mathrm{SL}_2(F)\) contains \(H^*=\langle D^H\rangle\). Indeed \(F_0Q/Q\) supplements \(R\), so \(H=QF_0\), and \(Q\) normalizes \(D\). This also gives \(H=QH^*\), since the image contains all conjugates of the translations. A lift of the Weyl involution of order two exists by conjugating an involution in a largest subgroup outside \(Q\). This uses only conjugacy in the simple **image**. Two full opposite translation groups generate that image.

Assume all translates of \(X\) by automorphisms of \(B\) lie in \(Q\). Use labels \(i,j,k\) as in FieldTranslate, identifying the copies of \(B,D,K\). The replacement of a largest subgroup \(A\) outside \(Q_i\) by \((A\cap Q_i)X_i\) gives a largest subgroup inside \(Q_i\), retaining every member in \(Q_i\). Hence every \(X_j\) lies in \(E_i\), and all \(X_i\) commute. Write \(t_i:B\to F\) for the parameter with kernel \(Q_i\), \(b_i:X_i\to F\) for the coordinate with kernel \(K\), and \(D_i^0=[X_i,B]\le K\) for the group denoted by \(L_i^0\) in FieldTranslate. Then
\[
      [u,s]\bmod Z_i=b_i(u)t_i(s)\in K/Z_i=F
                 \quad (u\in X_i,\ s\in B),
                                                               \tag{1}
\]
and this value vanishes only when the entire commutator is trivial.

The proof of [FieldTranslate §2](../../B6/FieldTranslate.md) now gives
\[
           E_i\ne E_j\quad\Longrightarrow\quad D_j^0\le Z_i.
                                                               \tag{2}
\]
For clarity, the use of the outside group there consists in conjugating \(X_j\le E_i\) by the chosen involutory lift of the Weyl element and then by a largest-subgroup generator. The disjointness of the two moved lines concerns \(X_i/Z_i\) only. The symmetry calculation uses (1), and replacement uses the projection of a largest subgroup of \(B\) to \(B/Q_j\), already a group of order \(q\). Thus no order assertion about the rest of \(H_i/Q_i\) enters that proof.

## 3. The normal closure without coset representatives

For \(E_i\ne E_j\) put \(N_{ij}=\langle X_j^{H_i}\rangle\le E_i\). We have the slightly stronger version of FieldTranslate (33)
\[
           [N_{ij},Q_i]\le D_j^0,\qquad
           w^2\in D_j^0\quad(w\in N_{ij}).                       \tag{3}
\]
Indeed \(Q_i\le B,\ [X_j,Q_i]\le D_j^0\) and (2) makes this bound invariant under \(H_i\). The generators are involutions and \(D_j^0\) is central in \(B\).

We claim \(X_j^g\le Q_j\) for every \(g\in H_i\). Otherwise transport by an automorphism taking \(j\) to \(i\) and \(i\) to \(k\), obtaining an involution \(a\in N_{ki}\setminus Q_i\), with \(E_k\ne E_i\). These are possibly **three** different labels. For every \(r\in H_i,\ u\in X_j,\ w=u^r\), both \(N_{ij},N_{ki}\) are normal in \(B\), so \((wa)^2\) lies in their intersection. By (3),
\[
        [w,w^a]=(wa)^4\in D_j^0\cap D_i^0\le Z_j .
\]
The value is fixed by \(r\), being in \(D_j^0\le Z_i\). On conjugating back we therefore obtain \([u,u^{rar^{-1}}]\in Z_j\). If \(b_j(u)\ne0\), (1) forces \(u^{rar^{-1}}\in Q_j\), since \(X_j^{rar^{-1}}\le E_i\le B\). Such \(u\) generate \(X_j\). It follows that for **every** \(W=X_j^r\)
\[
                               [W,W^a]=1.                       \tag{4}
\]

We next show
\[
                               [W,a]\le Z(Q_i).                 \tag{5}
\]
If \(E_j\ne E_k\), then \([W,X_k]\le D_j^0\cap D_k^0\le Z_k\), by (3) using \(X_k\le Q_i\), and by the action of \(B\) on \(X_k\). By (1), \(W\le Q_k\). Thus \([W,a]\le D_i^0\le Z(Q_i)\) by (3) at \(k,i\).

Suppose instead \(E_j=E_k\). Every \(W\) lies in a largest elementary subgroup of \(B\). Indeed take a largest subgroup inside \(Q_j\), necessarily containing \(X_j\), replace into \(Q_i\) retaining \(X_j\), and conjugate by \(r\). Thus by replacement
\[
                W\cap Q_j=W\cap E_j=W\cap E_k=W\cap Q_k .
\]
If \(W\le Q_j\), the proof of (5) is as before. Otherwise \(W\) does not commute with \(X_j\), and \(X_j^{r^{-1}}\) does not commute with \(X_j\) either. Consequently
\[
         |W\cap Q_j|=|C_W(X_j)|=|C_{X_j}(X_j^{r^{-1}})|=|K|
\]
by the fixed-line hypothesis for **each** nonzero parameter. Hence \(W\) maps onto \(B/Q_k\), and
\[
                         Q_i=(Q_i\cap Q_k)W .
\]
The commutators \([W,a]\) centralize \(W\) by (4). They also centralize \(Q_i\cap Q_k\). Indeed each member of this intersection changes \(w\in W\) and \(a\) only by central elements of \(B\), by (3) for \(N_{ij},N_{ki}\) respectively. This proves (5) in the remaining case.

By (5), \(a\) acts trivially on \(N_{ij}Z(Q_i)/Z(Q_i)\). This section is \(H_i\)-invariant and \(Q_i\) acts trivially there by (3). The normal closure of \(a\) in \(H_i\) maps onto the simple group, and therefore supplements \(Q_i\) by the Frattini hypothesis. Thus \(H_i\) acts trivially on the section. In particular every \(X_j^g\) lies in \(X_j Z(Q_i)\) and centralizes \(X_j\). This contradicts the assumed failure. The claim follows.

As in FieldTranslate §3, replacement now gives \(N_{ij}\le E_j\), so \(X_j\) centralizes this normal closure, which is therefore elementary abelian. Also \(N_{ij}\) centralizes every \(X_\ell\). For \(E_\ell=E_j\) use containment in \(E_j\), and otherwise use the intersection \(D_j^0\cap D_\ell^0\le Z_\ell\) and (1). Finally \([N_{ij},N_{ji}]=1\). For a generator \(X_j^g\), its commutators with \(N_{ji}\) lie in \(D_j^0\cap D_i^0\le Z_j\) since the two groups lie in \(E_i\cap E_j\). Conjugating back by \(g^{-1}\) preserves their values, and \(N_{ji}^{g^{-1}}\le E_i\), so (1) applies.

## 4. The second transport and conclusion

[FieldTranslate §4](../../B6/FieldTranslate.md) now applies with no further change. Its input on normal closures is exactly the conclusion of §3 and (3). The two involutions \(g,h\) are supplied by §2. In the first replacement the full projection or zero condition concerns only \(B/Q_k\). In testing the second transported group, disjointness for \(gag\) is again a calculation on \(X_i/Z_i\). In the two final generation steps \(D\) together with \(A_0^{gh}\), or with \((A^\beta)^h\), projects onto the simple group via opposite translations. Section 2 therefore supplies \(H_k^*\) in each case. This proves \([H_i^*,X_j]\le X_i\) for every pair. The join of the \(X_j\) is a nonidentity characteristic subgroup of \(B\) normal in \(H_i=H_i^* Q_i\), a contradiction.

Take \(Y=X^\alpha\nleq Q\). Then \(Y\cap Q=K\) as in FieldTranslate §5, by using the reverse translate and characteristicity of \(K\). Thus \([Q,Y]\le Y\cap Q\le X\). The normal closure of \(Y\) supplements \(Q\), since its image contains a nonidentity translation and the kernel of \(\pi\) is Frattini. It centralizes \(Q/X\) and contains \(L\). Also \(LQ=H\) since \(L\) maps onto the perfect image. The commutator homomorphism modulo \([X,L]\) from \(L\) to \(X/[X,L]\) for each member of \(Q\) gives \([Q,L]=[X,L]\).

Finally an odd-order member of \(L\) mapping into \(R\) fixes \(X\) pointwise. It fixes \(Z\) and \(X/Z\) and its order is odd. It fixes \(Q/X\) as well, hence all of \(Q\) by iterating the changes in \(X\). If \(C_H(Q)\le Q\) this member is trivial. Every element of \(R\) has such a lift since \(H=LQ\), by taking an appropriate power of a lift. Thus \(R=1\).

The additional comparisons in §3 use three labels among the same at most \(|B|!\) copies and the subgroup tables of \(B\). No additional field or induction assumption enters the extension.
