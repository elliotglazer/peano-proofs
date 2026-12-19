# Normalizer shifts inside the supporting simple group

Use the single support of [34 §3](../projective/34-descent.md) (also [38 §2](../projective/38-eight-labels.md)), or of [39 §2](../projective/39-support.md). In particular \(J\) is simple, \(x\) is the involution acting on it, and \(U\le C_J(x)\) is a four mapping into \(\Delta={\rm PSL}_2(r)\), \(r\) odd at least five. No order bound or catalogue assumption is used.

**Lemma IS.** The conjugacies (3) of either paper can be realized inside \(J\) itself:
\[
       \forall u\in U\quad x^a=xu\quad
            \text{for some }a\in C_J(U).
\]
In fact the subgroup of \(C_J(U)\) normalizing \(U\langle x\rangle\) maps onto the translation four by \(a\mapsto[x,a]\). A Sylow two-subgroup of this normalizer already maps onto it.

Choose \(h\in N_{C_J(x)}(U)\) cycling \(U^\#\). In the quotient a three-cycle is given by the quaternion calculation of [22 §1](../projective/22-dihedral.md). For a lift in the preimage of \(\Delta\), correct by its odd kernel to normalize \(U\), by Sylow conjugacy in the preimage of the four. The action is unchanged. If \(x\) is inner, it lies outside \(U\) since \(x\) centralizes the simple section and \(\Delta\) is centerless. Now choose one original conjugator \(g\in C_{\operatorname{Aut}(J)}(U)\) translating \(x\) by \(u\ne1\). Its commutator \(g^{-1}g^h\) lies in \(J\) by normality and translates \(x\) by \(u u^h\), centralizing \(U\). The three \(h\)-conjugates supply every nonzero direction. The assertions about the homomorphism and its Sylow image follow since \(U\) is fixed pointwise by this normalizer.

For [39](../projective/39-support.md) the same argument works before passage from the component \(K\) to \(J=K/Z(K)\). Take \(h\) in the subgroup \(D\le K\) of §1 using \(D/O(D)=\Delta\) and \(U\le D\). It fixes \(t,c\). The original element \(g\) of (2) preserves \(K\). Thus \(g^{-1}g^h\in K\), and on \(E/\langle c\rangle\) it has the translation already calculated. On \(E\) only the allowed shifts by \(c\) can intervene. In particular if some translation moves a vector in \(U\) by \(c\), then \(c\in K\). Indeed the translation lifts on \(E\) obtained in \(K\) differ from the original lifts by elements in the kernel of the action modulo \(c\). That kernel fixes \(U\) pointwise by [38 §1](../projective/38-eight-labels.md), and any such shift is a commutator with an element of \(K\).

The commutator uses the right-action convention. The argument does not assume that centralizers surject through a central two-kernel. It uses a lift through the odd kernel only at the three-cycle. All choices and conjugacies are bounded in the existing finite tables.
