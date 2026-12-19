# Fixed subgroups for an arbitrary nontrivial field group

## 1. Reduction and notation

By [09](09-descent.md), for a nontrivial field group in [01 §2](01-eight.md) at \(q>5\) we have
\[
             q=3^f,\qquad 1<g\mid f,\qquad f\text{ odd}.
\]
The alternative argument in 14–15 already excludes proper nontrivial field groups. We give an independent proof for every nontrivial field group, including the full one, without invoking those chapters. Assume a counterexample of least order among simple sections with these local data and a nontrivial field group. As in 06 §4 this is minimization over a bounded family. For each smaller simple group obtained in 06 with parameter greater than five the field group must therefore be trivial. We use the results [R1](ree/01-action.md), [R2](ree/02-centralizer.md), [R3](ree/03-law.md) **only on these smaller groups**. They use the trivial-field order computation of 11, independently of this induction. In particular no identification of any of them with a catalogue group is assumed.

Use the following choices at \(t\):
\[
   X=\text{translations at infinity in }L_t,\quad
   V=\text{square multipliers},\quad n=|V|=(q-1)/2,\quad
   T=\langle t\rangle\times V .
\]
Write \(s\in L_t\) for the projectivity \(x\mapsto-1/x\), and \(\Gamma\) for the pure field group. A Sylow four of the prime-field \({\rm PSL}_2(3)\) together with \(t\) gives the eight \(P\) of 01, and we may identify \(\Gamma=R\) by 06 §1. In particular \(\Gamma\) centralizes \(s\). The following facts are from [13](13-all-short.md):
\[
 \begin{split}
  &(n,gr)=1,\qquad r=[G:H],\quad H=C_G(t),\\
  &N_G(A)=N_G(V)=\langle t\rangle\times(V\rtimes
          (\langle s\rangle\times\Gamma))\quad (1<A\le V).
 \end{split}                                                     \tag{1}
\]
In particular \(V\) is a Hall subgroup for the set \(\pi\) of primes of \(n\), and every \(C_G(v)\), \(v\in V^\#\), lies in the displayed normalizer. The field action on \(V\) is faithful since the order of three modulo \(n\) is \(f\), by \(3^{f-1}-1<n\).

Fix a prime \(b\mid g\), take \(B\le\Gamma\) of order \(b\), and put
\[
  q_0=3^{f/b},\quad X_0=C_X(B),\quad V_0=C_V(B),\quad
  D=C_G(B),\quad \bar D=D/B.
\]
Here \(|X_0|=q_0,\ |V_0|=(q_0-1)/2\). A bar indicates this quotient. By [06](06-subfield.md), \(D=N_G(B)\) and \(O_{2'}(D)=B\).

## 2. Fixed data at a composite field degree

When \(f\) is composite, \(q_0\ge27\). By 06 §2 and the minimality assumption, \(\bar D\) has a normal simple subgroup \(K\) containing \(\bar P\), with
\[
 \begin{gathered}
    C_K(\bar t)=\langle\bar t\rangle\times {\rm PSL}_2(q_0),
    \qquad \bar X_0,\bar V_0\le {\rm PSL}_2(q_0),\\
    \bar D/K\simeq\Gamma/B,\qquad |K|_3=q_0^3,\qquad
                    |D|_3=g_3 q_0^3.                           \tag{2}
 \end{gathered}
\]
Here \(g_3\) denotes the full power of three dividing \(g\). To justify the quotient, \(K\) is transitive on its involutions by 01. Thus \(\bar D=K C_{\bar D}(\bar t)\). The centralizer was computed in 06, with the subfield group identified in the given coordinates and the remaining field action faithful modulo \(B\). The order at three follows from 11.

Inside \(K\), the centralizer of \(\bar X_0\) has odd part \(q_0^2\), all at three, by R1. The Sylow three-subgroups of \(K\) itself have exponent nine by R3, so in particular contain elements of order nine.

## 3. Fixed data at a prime field degree

Suppose \(f=b\), so \(q_0=3\). We claim that the only possibilities allowed by 06 are
\[
 \begin{array}{c|c|c|c}
     &|\bar D|&\text{number of involutions}& f\\ \hline
   \bar P\text{ normal}&168&7&7\\
   K={\rm PSL}_2(8)\text{ normal}&1512&63&3\text{ or }7 .
 \end{array}                                                     \tag{3}
\]
In both cases the odd part of \(C_{\bar D}(\bar X_0)\) is a power of three at most nine. In the second case \(|\bar D|_3=27\), and a Sylow three-subgroup contains an element of order nine.

Indeed \(C_{\bar D}(\bar t)=C_2\times A_4\), with a unique Sylow two-subgroup, by 06. Each involution of \(\bar D\) lies in a unique eight since every Sylow two-subgroup is abelian and the involutions are conjugate. If \(\bar P\) is normal then \(\bar D=N_G(P)/B\) by the uniqueness of involution lifts and \(N_G(P)\le D\). Its order is \(8\cdot21\). In this group the image of the generator of \(\bar X_0\) in the group of order 21 acts with order three on the eight and nontrivially on the normal seven. The centralizer of this generator has odd part three.

Otherwise 06 supplies the normal simple \(K\) containing \(\bar P\). The normalizer of \(\bar P\) in \(K\) is strongly embedded. In fact every involution in it belongs to \(\bar P\), by the odd index of that subgroup, and two different eights are disjoint off the identity. By [Part II, e12:strong](../../Embedding/12-recognition.tex) the only model with this Sylow order is \({\rm PSL}_2(8)\). Thus \(C_K(\bar t)=\bar P\), and \([\bar D:K]=3\) by the same centralizer argument as in §2. The simple subgroup has a cyclic nonsplit torus of order nine. These orders give the involution count in (3), and the constraint on the prime \(f\) follows from 06 (3) in each case.

For the centralizer assertion in the second case, \(\bar X_0\) has order three and is outside \(K\). The conjugation action of \(\bar D\) on \(K\) is faithful, since its kernel is normal with trivial intersection with \(K\), has odd order, and \(O_{2'}(\bar D)=1\). Every automorphism of \({\rm PSL}_2(8)\) acts as a semilinear projectivity on its nine Sylow two-subgroups. Here is a direct check. The action on them identifies the inner subgroup with its faithful natural action, and an automorphism fixing all nine points induces the identity on this permutation group. After a projectivity a normalizing permutation fixes infinity, zero and one. It then normalizes both the translations and the nonzero multipliers, so is additive and multiplicative and hence a field map. We used here that every determinant class in characteristic two is a square. Therefore a generator of \(\bar X_0\) has nontrivial field action \(2^j,\ j=1,2\). It cannot fix an element of order seven or nine in \(K\), since comparison of eigenvalues would give \(2^j\equiv\pm1\) modulo the corresponding order. No prime other than two or three can now divide its centralizer. A centralizer with full three-part would contain a Sylow three-subgroup and thus an element of order nine of \(K\). This proves the bound.

## 4. Fixed orders without a coprimality assumption on the field prime

Let \(A\) be a three-group normalized by \(V\Gamma\) on which every nonidentity element of \(V\) acts fixed-point-freely. Write \(A^B=C_A(B)\). Then
\[
               |A|=q^m,\qquad |A^B|=q_0^m                       \tag{4}
\]
for an integer \(m\ge0\). Moreover for a generator \(\beta\) of **any** subgroup of \(\Gamma\), of order \(l\), any element \(u\beta\in A\rtimes\langle\beta\rangle\) with \((u\beta)^l=1\) is conjugate to \(\beta\) by \(A\).

To verify this, use a central series of \(A\) with elementary abelian characteristic layers, formed successively by taking the elements of order dividing three in the center of each quotient. The action of \(V\) stays free off zero in each layer by coprime lifting. For a layer \(W\), the cyclic generator of \(V\) has only eigenvalues of exact order \(n\). Its irreducible factors over \(\mathbb F_3\) have degree \(f\) by the order calculation following (1), and are separable. On each isotypic part, adjoining this generator as a scalar gives a vector space over \(\mathbb F_q\). Since the field generator of \(\Gamma\) conjugates the cyclic generator of \(V\) to its \(3^{f/g}\)-th power, it preserves each part and acts as a Frobenius-semilinear transformation. The same assertion for \(\beta\) uses the corresponding Frobenius power of order \(l\).

On each part there is a basis fixed by \(\beta\). For a vector \(w\) the vectors
\[
                   \sum_{j=0}^{l-1}\beta^j(cw),
                        \qquad c\in\mathbb F_q
\]
are fixed. Their span, allowing every \(w\), is the whole space by linear independence of the distinct field powers as functions of \(c\). Indeed a linear functional annihilating all the sums gives for each \(w\) a polynomial identity in \(c\) with distinct powers of three below \(q\). The coefficient of \(c\) forces that functional to kill \(w\). The fixed dimension over the fixed field is thus the original dimension over \(\mathbb F_q\). In each coordinate the kernel of \(1+\beta+\cdots+\beta^{l-1}\) is the image of \(1-\beta\). Indeed the trace is nonzero by the same independence, so is onto the fixed field, and the dimensions agree. This reasoning includes \(3\mid l\).

For conjugacy, work first modulo the lowest nontrivial central layer, then lift the conjugator. The remaining element is \(w\beta\) with \(w\) in this layer and trace zero, and the preceding additive assertion finishes the conjugation. Likewise a fixed coset modulo that layer has a fixed lift: if a lift \(a\) satisfies \(\beta(a)=a w\), the same trace calculation adjusts \(a\). Multiplication of fixed orders now proves (4). In particular no use of coprime fixed-point lifting at the prime three has been made for \(B\).

One other fixed-point observation will be useful. If a nontrivial elementary abelian group in any characteristic prime to \(n\) admits \(V\Gamma\) with free \(V\)-action off zero, then \(B\) has a nonzero fixed point. Indeed over a splitting field the faithful weights of \(V\) occur in \(B\)-cycles of length \(b\), by faithfulness of the action on \(V\). The sum of the translates of one nonzero weight vector lies in distinct summands and is nonzero. Existence of a fixed vector descends by matrix rank. This argument works even in characteristic \(b\).

All series in this proof are constructed in subgroups of the input table, and the fixed-field equations use at most \(f\) powers and matrices of dimensions bounded by the table order. The splitting-field argument uses the cyclic-weight bounds of Part I.3. The use of a smaller group in §2 is conditional only on the results R1–R3 with trivial field group, and it does not pass a conclusion about identifying such a group back to the present case.

