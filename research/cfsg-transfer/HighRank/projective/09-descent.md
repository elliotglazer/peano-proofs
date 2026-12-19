# Removing the other characteristics for arbitrary odd field groups

## 1. The fixed order at five

The following single numerical input will be used at the bottom of an induction:
\[
          q=5,\quad g=1\quad\Longrightarrow\quad r=1463.         \tag{1}
\]
Here the ambient group is simple, has abelian Sylow two-subgroups and an involution centralizer \(C_2\times{\rm PSL}_2(5)\). We use the ordinary result stated in [Enguehard, *Caractérisation des groupes de Ree*, p. 51, the paragraph on \(q=5\)](https://www.numdam.org/item/AST_1986__142-143__49_0.pdf#page=3), citing Janko, *A new finite simple group with abelian 2-Sylow groups and its characterization*, Journal of Algebra 3 (1966), 147–186. Its three hypotheses are absence of index two subgroups, abelian Sylow two-subgroups and the given direct product centralizer. These follow from simplicity, 01 (1), and 01 §4. The order assertion there is \(175560\), giving (1) by division by 120. For the arithmetic transfer, the entire centralizer has order 120. Thus [Fixed, F4 and F5](../transfer/Fixed.md) apply to this bounded order assertion. Only the ordinary numerical equality for this one parameter is used here. It does not furnish a word certificate for any presentation.

In particular every prime divisor of \(r=7\cdot11\cdot19\) exceeds five.

## 2. A prime extension at five

Assume \(q=5^b\), \(g=f=b\) a prime greater than five. We show that this case is impossible. We have \(\epsilon=1\), \(3\mid n\) and \(q^2\mid r\) by [07 §4](07-rotation.md). Thus we can use the same six groups as in [08](08-characteristic.md). We give the changes to that proof explicitly.

First, for a vertex \(U=U_i^\pm\), \(C_{H_i}(U)=\langle i\rangle U\) still holds. In projective coordinates with \(U\) the translations, a semilinear normalizer acts on \(U\) by \(x\mapsto c x^\sigma\). Triviality gives \(c=1\) and \(\sigma=1\). Thus \(K_U/U\) is still abelian inverted by \(i\). At another letter \(j\), the subgroup \(C_{K_U}(j)\) is inverted by \(i\in H_j\). Its projection into the abelian odd field quotient must therefore be trivial. So it lies in \(L_j\), and the alternatives of 08 §2 hold again. In the no-neighbor case the order of \(N_{H_i}(U)\) has \(5\)-part \(q\) since \(b>5\). Consequently the commuting-pair graph has degree two. In the unlike-sign contradiction of 08 §3 it suffices to obtain \(\langle k\rangle L_k\le N_G(V)\), which contains \(u\) even with the extra field group. The like-sign case again supplies \(M\) elementary of order \(q^3\), normalized by \(\mu\).

For a single \(1\ne x\in U_i^+\), the centralizer \(C_{H_i}(x)\) has Sylow two-subgroup \(\langle i\rangle\), since the field group is odd and the inner centralizer is \(U_i^+\). Therefore \(C_G(x)\) still has a normal odd complement \(K\), normalized by \(F\) and containing \(M\). We need only
\[
                             3\nmid |K|.                          \tag{2}
\]
At each \(j\in F^\#\), \(C_K(j)\cap L_j\) is odd and contains \(U_j^+\). Hence it is contained in the projective Borel normalizing \(U_j^+\). Indeed any element moving the fixed point of this Sylow group would give two different translation groups and thus all of \(L_j\), by double transitivity and generation. The projection of \(C_K(j)\) outside \(L_j\) has order dividing \(b\). The Borel has order \(q(q-1)/2\), prime to three, and \(b\ne3\). This proves (2) by taking an \(F\)-invariant Sylow three-subgroup of \(K\) and applying generation by fixed points. This argument does not require \(C_{H_i}(x)\) to have trivial field projection.

Finally the last contradiction of 08 §4 applies. In fact \(\mu\) still has odd torus centralizer in \(L_u\) and odd field extension over it. The order-five element obtained there commuting with an involution belongs to its inner group since \(b\ne5\). It contradicts (2).

## 3. The induction

For any \(q>5\) and odd \(g\) in [01 §2](01-eight.md), we now have
\[
                         q=3^f,\quad f\ge3\ \text{odd}.          \tag{3}
\]
If there is a counterexample, minimize the order among simple sections carrying the tested data, as in [06 §4](06-subfield.md). For \(g=1\) use 08. Otherwise take any prime \(b\mid g\). Since \(p\ne3\), the smaller field \(q_0=q^{1/b}\) in 06 is at least five. If it exceeds five the smaller simple group in 06 (2) contradicts minimality, independently of its actual field group. Thus \(q_0=5\), and \(p=5,\ g=f=b\). The smaller simple group has parameter five and no field extension. By 06 (3) and (1), \(b\) divides 1463, so §2 gives the final contradiction.

The local tests, field subgroups and conjugations in this proof have the bounds of 01, 06 and 08. Only (1) is a transferred fixed case. The induction is on tested section data and does not require a catalogue test on any unknown smaller section.

## 4. An unrestricted consequence for the rotation

Now \(\mu\) acts outside the image of \(R\) on \(W\), except possibly at the bounded case \(q=27,\ g=3\). To see this first prove by the same smaller-section argument that \(\mu\) is nontrivial on \(W\) when the repeated prime descent stays above \(q_0=3\). More precisely:

* If \(g=1\), [07 §4](07-rotation.md) gives fixed-point-free action.
* For \(b\mid g\) prime with \(q_0>5\), a nontrivial action at the smaller group in 06 implies a nontrivial action at the larger, by restriction.
* If \(f=b\) prime \(>5\), 07 §4 applies directly. When \(f=5\) the same proof at \(p=3\) still applies, since \(5\nmid q(q^2-1)\) at \(q=3^5\). When \(f=3,\ g=3\) use the separate argument below.

At \(q=27,\ g=3,\ d=7\), \(R\) acts faithfully on the order-seven torus, so the nontriviality of the \(\mu\)-action follows from 07 §3 also here. That proof removes the entire field factor before comparing the fixed orders, even when three divides \(g\). The order-three image is necessarily the same as the field image at this one parameter.

Consequently \(\mu\) is nontrivial for every \(q=3^f>5\) in the setting of 01. If that action were in the image of \(R\), it would belong to its order-three subgroup, by faithfulness. In particular \(3\mid g\). Take \(b=3\) in 06. If \(f>3\), then \(q_0>5\) and the smaller action is nontrivial on \(C_W(B)\) by the preceding induction. But \(B\) is precisely that order-three subgroup, a contradiction. Thus outside the single pair \((q,g)=(27,3)\) we have proved
\[
                 q^2\mid gr,\qquad
              \frac{gr(q-1)}{q^2}\text{ is an irreducible degree}.
                                                               \tag{4}
\]
This uses [05](05-moving.md) and does not assert that \(g=1\).

