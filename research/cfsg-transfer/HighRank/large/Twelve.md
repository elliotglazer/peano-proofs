# Elimination of widths twelve and eighteen

Assume one of the seven configurations of [Bridge](Bridge.md), and continue the notation of [SharedCentralizer](SharedCentralizer.md). For a shared involution \(t\) write
\[
    W=W_t=(t-1)V,\quad F=W^\perp,\quad U=F/W,\quad Z=N/\langle t\rangle,
       \qquad m=2r,\quad k=w-m .
\]
The case of interest is plus type with the Clifford action of multiplicity one,
\[
                      4k=2^r,\qquad \dim U=\dim Z=2^{r-1} .            \tag{1}
\]
Thus the candidates are \(w=12,18,28\). Write \(\mathcal T=t^\Gamma\) and \(I=I_t=\{v\in\mathcal O:t\in D_v\}\). Recall \(I\) consists of the nonzero singular vectors for the second form \(Q\) on \(W\), whose polar pairing is \(\beta\). Every vector of \(W\) is singular in the original \(V\).

**Theorem.** Only \(w=28\) can occur in (1). At that width, the sets of \(Q\)-nonsingular vectors of the various \(W_s\), \(s\in\mathcal T\), are pairwise disjoint.

## 1. Parity

Take hyperbolic pairs \(e_i,f_i\) for \(Q\) on \(W\), \(1\le i\le r\). On \(Z\oplus U\) use \(p_i=A_{e_i}\), \(q_i=A_{f_i}\), the operators of [Clifford (7)](Clifford.md). They are self-adjoint for the orthogonal sum of the two nonsingular alternating pairings on \(Z,U\), and interchange the summands. The projections \(p_i q_i\) commute, and \(q_i p_i=1+p_i q_i\). For the simultaneous kernel of all \(p_i\) take a nonzero vector \(a\). By the matrix-unit decomposition of [PureSpinors (4)](PureSpinors.md) and (1), this kernel is one-dimensional, and the vectors \(q_J a\) for all subsets \(J\) of indices are a basis. The vector \(a\) belongs to one summand, since the joint kernel splits according to the summands. Thus even subsets give a basis of that summand, and odd subsets a basis of the other.

Only complementary index sets can pair nontrivially. Indeed the adjoint of projection \(p_i q_i\) is the complementary projection \(q_i p_i\), so two vectors with the same bit at \(i\) are perpendicular. If \(r\) were odd, complementary index sets would be in opposite summands, also perpendicular. This contradicts nonsingularity and eliminates \(r=5,\ w=18\).

## 2. Recovering \(t\) from a nonsingular vector

Fix \(c\in W\) with \(Q(c)=1\). Then \(c\notin\mathcal O\), by [Movement (4)](Movement.md). That equality uses only the second form and the actual additions, as noted there. Define
\[
              J_c=\{v\in\mathcal O:c\in X_v\},\qquad Y=\langle J_c\rangle .
\]
By [Opposites (1)](Opposites.md), \(Y\) is totally singular in \(V\). In fact
\[
                         J_c= I\cap c^{\perp_\beta}.                   \tag{2}
\]
First, the right side is contained in \(J_c\) by [Shared (1)](Shared.md). It spans \(c^{\perp_\beta}\). Choose the last hyperbolic pair with \(c=e_r+f_r\), by taking a singular vector pairing to one with \(c\) and its sum with \(c\). The other pairs already span their complement to the line of \(c\) in \(c^{\perp_\beta}\), and \(c+e_1+f_1\) supplies the last direction.

Hence \(Y\) is perpendicular in \(V\) to \(c^{\perp_\beta}\), so \((t-1)Y\le\langle c\rangle\) by the definition of \(\beta\). For \(v\in J_c\), if \(tv=v+c\) then \(v+c\) is a class vector. But \(D_v\) toggles \(c\) and \(c+v\) in \(X_v\), since \(c\ne v\). This contradicts \(c\notin\mathcal O\). Thus \(Y\le F\).

The projection of \(Y\) into \(U\) is totally singular and invariant under \(R_c\), the stabilizer in \(R\) of \(c\). This group acts irreducibly on \(U\). For each \(i<r\), the orthogonal additions at \(e_i\) or \(f_i\) with parameter \(c\) fix \(c\), so by Clifford (9) the algebra of \(R_c\) contains \(A_c A_{e_i}\) and \(A_c A_{f_i}\) on \(U\). These give the full matrix units of degree \(2^{r-1}\), as \(A_c^2=1\) and it commutes with these coordinate operators. This degree is exactly \(\dim U\). Therefore the projection is zero. We have \(Y\le W\), and (2) follows from \(W\cap\mathcal O=I\) and Shared (1).

Choose \(v,u\in J_c\) with \(\beta(v,u)=1\), for example the first hyperbolic pair above. Then
\[
                           D_v\cap D_u=\langle t\rangle .               \tag{3}
\]
On \(W\) the two groups act by additions at \(v,u\). An addition at \(v\) fixing its dual \(u\) is trivial, so the intersection lies in \(N\). Now use \(K_v\cap K_u=\langle t\rangle\) in [Clifford §§1–3](Clifford.md), with \(K_v=D_v\cap N\). If \(c\in W_s\) for any \(s\in\mathcal T\), it is nonsingular for the second form there since \(c\notin\mathcal O\). Applying (2) there gives \(v,u\in I_s\) and hence \(s=t\) by (3). This proves the asserted disjointness. It does not require a globally chosen sign identification between different second forms.

## 3. Conjugates in a point group at width twelve

Assume now \(r=k=4\), \(m=8,\ w=12\). Fix \(v\in I\), and consider \(\mathcal T\cap D_v\). The action of \(D_v\) on \(W\) has parameter space
\[
                  J=v^{\perp_\beta}/\langle v\rangle
\]
of dimension six and plus type, with kernel \(K_v\) of order \(2^5\). Write \(e_4=v\). The even orthogonal group on the first three hyperbolic pairs is realized in \(R_v\), by extending it to fix the last pair. It permutes the 35 nonzero singular parameters in \(J\) transitively. Indeed a singular vector can be completed to a hyperbolic basis, the parity adjusted by a symmetry fixing the target. The count is \(7\cdot5\) by the dot product on two binary three-spaces.

The number of members of \(\mathcal T\cap K_v\) is either \(1\) or \(31\). In fact \(K_v/\langle t\rangle=\ker(A_v|_Z)\) is four-dimensional, with basis the four subsets of \(\{1,2,3\}\) of the specified parity in §1, missing the fourth bit. On this kernel the image of \(R_v\) contains all elementary additions in that basis. For two distinct subsets of that parity the two differing bits can be toggled by a product of two corresponding insertions or deletions, one per bit, with the orders chosen to take the first subset to the second. The product kills every other basis vector since the two prescribed input bits determine the third by parity. The corresponding operator with identity added is realized by Clifford (9) at the first of the two perpendicular coordinate vectors, with the second as parameter. This addition fixes \(v\) on \(W\). Hence the nonzero vectors of the kernel form one orbit. The group \(N\) interchanges the two lifts of each such vector by the extraspecial pairing, proving the count.

There is a conjugate \(s\in D_v-N\). Otherwise the hypothesis of [PureSpinors](PureSpinors.md) holds, since it transfers to all \(v\in I\) by transitivity of \(R\). For the second conjugate \(s\in N-\langle t\rangle\) given there, its (6) gives \(\dim(B_t/W)=8=\dim U\), where \(B_t=\sum_{a\in\mathcal T\cap N}W_a\le F\). Thus \(B_t=W_t^\perp\). The same holds at \(s\), and its (7) gives \(W_s=W_t\). This contradicts §2 by taking any nonsingular vector of \(W_t\).

For any \(s\in\mathcal T\cap(D_v-N)\) choose its nonzero parameter \(b\in J\), represented in the first three pairs. In \(W\) the difference space of the addition at \(v\) is \(\langle v,b\rangle\), so \(b\in W_s\cap W_t\). Section 2 forces \(Q(b)=0\). Thus only the 35 nonzero singular parameters occur, and all occur equally often.

## 4. Counts on the eleven-dimensional point group

Fix a parameter \(b\) as in §3 and a conjugate \(s\) above it. The group \(N\) fixes \(v\), normalizes \(D_v\) and preserves the whole fiber above \(b\). On \(Z\) the action of \(s\) is \(1+A_v A_b\) by Clifford (9). The rank of \(A_v A_b\) here is two. To see this, complete \(v,b\) to the first two positions of a hyperbolic basis. On the subsets of either parity it removes both corresponding indices if present and is zero otherwise, giving two independent outputs. Thus \(C_N(s)\) lies in the inverse image in \(N\) of \(\ker(A_v A_b|_Z)\), a subgroup of index four. In particular \([N:C_N(s)]\) is divisible by four. Each \(N\)-orbit on the conjugates in this fiber therefore has size divisible by four. There are at most \(|K_v|=32\) elements in the entire fiber.

Combining §§3–4 there are integers \(1\le j\le8\) and \(\epsilon\in\{0,1\}\) such that
\[
                   n=|\mathcal T\cap D_v|=1+140j+30\epsilon .           \tag{4}
\]
This set is an orbit of \(\Gamma_v\). Given \(s\) in it, take a conjugation from \(t\) to \(s\), carrying \(v\) into \(I_s\). A member of \(R_s\) centralizing \(s\) carries that image back to \(v\) by transitivity in Shared. Conversely \(\Gamma_v\) normalizes \(D_v\). Thus \(n\) divides \(|\Gamma_v|\).

The kernel of \(\Gamma_v\) acting by conjugation on \(D_v\) is a 2-group. Indeed the action is dual to that on \(X_v/\langle v\rangle\). An element in the kernel acts on \(X_v\) by an addition at \(v\), and the kernel on \(X_v\) itself is a 2-group since it acts trivially on \(V/X_v\) by polar duality. The matrices trivial on both spaces are upper unitriangular in an adapted basis. Consequently every odd prime divisor of \(n\) divides \(|\mathrm{GL}_{11}(2)|\). By factoring \(2^i-1\), \(1\le i\le11\), the allowed primes are
\[
                   3,5,7,11,17,23,31,73,89,127 .
\]
The entries below give \(n\) and the remaining factor after division by all powers of the allowed primes. Primality of the remaining factors is unnecessary.

| \(j\) | \(\epsilon=0\) | remaining | \(\epsilon=1\) | remaining |
|---:|---:|---:|---:|---:|
| 1 | 141 | 47 | 171 | 19 |
| 2 | 281 | 281 | 311 | 311 |
| 3 | 421 | 421 | 451 | 41 |
| 4 | 561 | 1 | 591 | 197 |
| 5 | 701 | 701 | 731 | 43 |
| 6 | 841 | 841 | 871 | 871 |
| 7 | 981 | 109 | 1011 | 337 |
| 8 | 1121 | 1121 | 1151 | 1151 |

Only \(n=561=3\cdot11\cdot17\) remains.

## 5. The element of order seventeen

Take an element \(g\) of order 17 in \(\Gamma_v\). It acts nontrivially on \(D_v\) by the kernel calculation. Since \(2^4\equiv-1\bmod17\) and the order of two modulo 17 is eight, \(D_v\) splits as the fixed three-space and an irreducible moving eight-space \(B\). Over a finite splitting field the eight eigenindices on \(B\), after choice of a primitive root, are
\[
                         \pm1,\ \pm2,\ \pm4,\ \pm8 .
\]
They occur once each by the Frobenius orbit and the dimension. No three distinct indices sum to zero modulo 17. A pair of opposite indices leaves the third, and for three distinct absolute values the largest exceeds the sum of the other two while the total is at most fourteen.

The trilinear form \(\tau_v\) is invariant under \(g\), so it vanishes on \(B^3\) by alternation and the index test. If \(a\notin B\), the contraction \(\tau_v(a,-,-)\) restricts to a \(g\)-invariant form on \(B\), since \(ga-a\in B\). If this restriction is nonzero it has rank eight by irreducibility. If zero, the full contraction descends to \(D_v/\langle a\rangle\), of dimension ten, with an isotropic subspace of dimension eight. Hence its rank is at most four, for its map on the eight-space has image in an annihilator of dimension two and there are only two further directions.

Every parameter \(a\in\mathcal T\cap D_v\) has contraction rank six by [Tensor (3)](Tensor.md) since its difference rank on \(V\) is eight. The two preceding possibilities exclude all \(a\notin B\). This would leave at most 255 nonzero choices, contrary to 561. The proof is complete.

## 6. Checks and boundaries

In §2 the two notions of singularity are distinct. The impossibility of a shared nonsingular vector concerns the second forms and uses characteristic two type at other involutions through Opposites. In §4 the difference ranks of \(s\) on \(W,U,V/F\) are \(2,2,2\). Their sum gives a lower bound of six for a rank-eight transformation. A proposed count treating the lower bound as sharp would lose possible lifts. The calculation only uses the divisibility by four and allows all 32 lifts before the prime test. In §5 a zero restriction to \(B\) does not force the whole contraction to be zero. The quotient by the radical vector \(a\) is needed for the rank-four bound.

The immediate inputs are [Opposites](Opposites.md), SHA-256 **20D3A13D8146C4742283C7C11F1AABD79500E000F069178D387352A88DBD8D2A**, [PureSpinors](PureSpinors.md), **C7484B3AD9E8FD79D4AAAB6A32807C5A5D5D524A7EC8B8A48770F6D6576BBE82**, and [SharedCentralizer](SharedCentralizer.md), **A9AB43DCC31B88A4F5B0E0CCFBC5BC9C05B6625C1584D23B89FF4054DEF7BA0B**. This eliminates the entire width-twelve case of Bridge before any [source recognition from a Conway quotient](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/Yardstones/M3aba7dc4b8a8/Definitions.lean#L128-L139). It does not claim the corresponding case for groups lacking characteristic two type.
