# Wreathed Sylow subgroups. Dependency and arithmetic audit

## 1. What the character calculation proves

For \(G\) simple in the wreathed case, start with the centralizer quotient
\[
        H=C_G(z),\quad O=O_{2'}(H),\quad
        Y=J_\delta/C_k\triangleleft H/O,\quad
        [H/O:Y]=|\Gamma|,
\]
where \(J_\delta\) is \(\mathrm{GL}_2(q)\) or the full isometry group \(\mathrm{GU}_2(q)\) for \(\delta=1,-1\), respectively. Here \(m=(q-\delta)_2\ge4,\ k=(q-\delta)/m,\ h=\delta q\equiv1\bmod4\). Keep the previously established fusion and ordinary selection hypotheses. In particular all involutions are conjugate, the base \(B\) is \(C_m^2\), \(E=\Omega_1(B)\), and the action at the base permutes the three specified axes. The local hypotheses are those of [the plane character calculation](w-local.md). The reduction to these hypotheses, including the stated input on dihedral groups, is separate.

Subject to them, the direct path gives
\[
  \begin{gathered}
    \Gamma=1,\qquad O=C_a\le Z(H),\qquad
    a=[C_O(E):C_O(E)\cap O_y]\mid k,\qquad H\simeq J_\delta/C_{k/a},\\
    [G:H]=q^2(q^2+\delta q+1).
  \end{gathered}
\tag{1}
\]
The index expression for \(a\) uses \(y\in E^\#\setminus\{z\}\) and \(O_y=O_{2'}(C_G(y))\). In (1) writing \(O=C_a\) records its abstract cyclic type. The two group identifications in [the recognition theorem](wr-recognition.md) then determine \(k/a=\gcd(3,q-\delta)\), giving
\[
              |G|=q^3(q^2-1)(q^3-\delta)/\gcd(3,q-\delta).
\]
The value \(\gcd(3,q-\delta)\) is used only after recognition. Requiring it earlier would leave an unnecessary scalar hypothesis.

## 2. Proof order

| Step | Inputs | Output passed forward |
|---|---|---|
| [Local isometry](w-local.md), [Fourier differences](w-fourier.md), [Gram alternatives](w-gram.md) | Local structure, fusion and ordinary projection | The two integral configurations, the axial correction and the congruence modulo \(m^2\) |
| [Degrees](wc-degrees.md) | Both alternatives, one involution class, odd kernel and odd field quotient | The first configuration, all signed degrees and the index \(e^2q^2(h^2+h+1)\) where \(e=[O:C_O(y)]\) |
| [Even columns](wc-even.md) | First configuration and local projection | The values at all elements with involution power \(z\), including the preimage of \(Y\), and the odd-order identities |
| [Compatible twists](wc-twist.md) | Weighted projection, Fourier pairing formulas and the actual index just computed | Every compatible odd linear character is trivial |
| [Field quotient](ws-field.md) with [the affine calculation](rep-field-borel.md) | The twist obstruction at the field characters, the degree \(q(q+\delta)\) and its even values, plus the projective field action | \(\Gamma=1\) |
| [Fixed spaces](wc-fixed.md) | \(\Gamma=1\), even values, local table and the cyclic odd torus | Upper bound \((q^2-1)(1-1/a)\) on the dimension moved by \(O\) |
| [Inertia](wc-inertia.md) | Fixed-space bound and the actual values on the three cosets \(zO,yC_O(y),zyC_O(y)\) | (1), via equality of all dimension bounds |
| [Recognition](wr-recognition.md) | (1), including the precise quotient isomorphism and index | Model and exact scalar divisor |

The field argument precedes both the fixed-space estimate and the odd-core argument. In particular the field proof's need for a large projective inertia group does not authorize a prior replacement of \(H/O\) by \(Y\). Conversely the proof of the index keeps the factor \(e^2\) until the final centrality statement. No assertion of (C), no smaller wreathed recognition and no two-cover exclusion are needed after the initial wreathed local inputs along this path. The reference in the fixed-space calculation to the two-cover note is to its introductory torus calculation only, proved again there under \(\Gamma=1\).

## 3. Checks against possible failures

### Multiplicities in the order calculation

A lift of \(zO\) of order two must be \(z\). The number of lifts of each noncentral involution is \(e\), by Sylow conjugacy over the odd kernel, with no extra factor \(|\Gamma|\). The scalar in the class product is \(\chi(z)/\chi(1)\). The trace on a signed coordinate is therefore \(\chi(z)^2/\chi(1)\) with the signed degree in the denominator. If a conjugate rather than a square is used here, the values happen to be real at involutions, but reversing the sign only in the numerator would give a wrong equation.

In the two odd-index tests the common numerator is exactly
\[
         h^2B^2-2hAB+A^2
\]
with denominators \(AB(B-A)\) and \(AB(A+B)\), respectively. It cannot vanish since the normalized class sum on \(\Delta_{ij}\) is strictly positive. Their ratio gives \(B=hA\). The last equation for \(X=b_0(1)\) factors as \((X-h^3)(hX-1)=0\). For \(m=4\), the chosen pair is \(1,3\), the free triple is \((1,3,0)\), and neither odd coordinate is reflected. The competing reflected degrees at \(a_M\) are \(-h^3\), which gives signed degree \(-1\) for \(b_M\), and \(h^2+h+1\), whose sum with \(h^3\) has 2-part exactly four. The congruence requires at least sixteen.

### Labeling on the cyclic torus

The Gram calculation permits interchanging \(i\) and \(i+m/2\) when the corresponding two signed pairs are attached to the repeated orbits. This is invisible at involutions. It would change the sign of the value of \(a_i\) on the \(m^2/2\) elements of order \(2m\) in the Sylow group. The ordinary scalar product against \(A_i\) would differ by
\[
                    -2(m^2/2)/(2m^2)=-1/2.
\]
The unaltered contributions sum to \((k^2+3\delta k)/2\), an integer since \(k\) is odd. This fixes the labels without a convention about the odd-order part of the torus. The class type with 2-part of exponent \(m\) in a cyclic Sylow torus of order \(2m\) must also be included when the odd part is nontrivial. On the preimage of \(Y\) the row \(p\) used for the field and fixed-space arguments has the simple value \(A_0+B_0\) whenever the involution power is \(z\). It is independent of all those possible interchanges.

### A twist without a principal position

The substitution in the twist argument fixes every odd-order root of unity, so it fixes the twist and the eigenvalues of the weighted projection even if the twist is nonreal. It interchanges the two odd labels at \(m=4\). The norm-eight test does not silently assume that the principal row is selected. Its five specified coordinates have the unique norm-eight minimum \((-1,-1,1,1,-2)\) at \(o_M\). A nonzero common coefficient \(c\) at the \(c_j\)'s would already cost at least \(19/2\) at any orbit in the smallest case. The orientation change between types \(I'\) and \(I\) affects only the labels \(0,M\) in the tests. Odd residues and \(2i\) are unchanged. The final forbidden degree \(-h(h^2+h+1)\) differs from 1 by a number with 2-part four. Thus the only possible integral degree in the prescribed congruence is 1, contradicting the exclusion of the genuine principal row for a nontrivial twist.

### The two uses of the fixed subgroup

At the fixed-space step \(K/A_i\) is cyclic of order \(k\), but no \(A_i\) itself need be cyclic. In an odd fiber prescribed by \(\bar u\in K/A_z\), the proportion projecting trivially at \(y\) is \(1/a\) precisely on \(D=A_yA_z/A_z\) and zero off it. The proof lifts fixed cosets of \(A_y\cap A_z\) for a 2-element. Equality of the groups \(A_i\) is unnecessary. The induced correction has value \(mk/a\) on the relevant axis, giving the coefficient \(\delta\), also for the nonsplit sign. The multiplicities of the nonzero residue positions force the residual expression in [the fixed-space calculation, (8)](wc-fixed.md) to be nonnegative term by term. At \(m=4\) one can choose the two distinct nonzero indices 1 and 2. For the trivial odd label in the opposite torus a nonfixed odd exponent is still available.

At inertia, each of the two character lists has \(a-1\) entries. A character in both lists counts twice. The common representative of the two occurrences has multiplicity at least \(2(q-\delta)/a\) by testing the four-group character at \(z,y,zy\). In the invariant case the positive central half of the multiplicity representation gives the stronger bound \((q^2-1)/a\) for the two occurrences. The joint lower bound is exactly \((q^2-1)(1-1/a)\). The equality forcing all the relevant constituents to be linear is obtained before using commutativity of \(O\). When \(a>1\), \(q\ge11\) follows from \(ma\mid q-\delta\), so the alternating-pairing argument in the central lifting proof does not encounter \(q=9\). When \(a=1\) the dimension bound already gives \(O=1\), including \(q=3,5,7,9\).

The final argument on the projective line first yields \(q\nu_t=0\) inside a group of exponent dividing \(a\), then \(q(\vartheta_c-\vartheta_0)=0\). Both cancellations require \(\gcd(a,q)=1\), which follows from \(a\mid q-\delta\). This step would fail for an arbitrary defining-characteristic module. The semidihedral supplement below does not use it.

## 4. Arithmetic and other interfaces

The ordinary matrix calculations may use Volume I, Chapter 3, especially the lemmas labeled `c03:linear`, `c03:quotient`, `c03:degree`, `c03:cyclotomic`, `c03:induction` and `c03:clifford`. In the determinant-normalized intertwiner construction each group element requires a linear system and at most one adjoining root of degree at most the dimension of the representation. Scalar variations are enumerated among roots of unity of order dividing the product of that dimension and \(|O|\). The resulting group of pairs has at most \(|H|\,\theta(1)|O|\) elements. The Fourier and class-sum equalities use finite sums on the given input, with rational identities verified by cross multiplication.

The [semidihedral inertia theorem](wc-sd-inertia.md) and [defining-prime module argument](wc-sd-module.md) reuse only the odd central lifting proof and ordinary character methods. They concern \(h\equiv-1\bmod4\), with a different local plane cover, an extra common fixed-group hypothesis, and no direct identification by the wreathed degree calculation. In particular the defining-prime rank theorem assumes a normal \(p\)-group \(H^\infty\cap O\), supplied by coverage at the other odd primes. Its strict bound is a sufficient numerical condition. The prime-field case has the separate argument in [§7](wc-sd-module.md#7-a-direct-exclusion-for-prime-fields).
