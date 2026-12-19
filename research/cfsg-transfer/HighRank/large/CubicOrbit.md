# The four orbits of the point stabilizer at width twenty-eight

Use [Cayley](Cayley.md), with \(D=D_v\) of dimension 27, \(E=X_v/\langle v\rangle=D^*\), \(H=\Gamma_v/D\) and the 27 weight positions as there. The coordinate pairing between the two spaces is the ordinary dot product. We write \(f\) on either space for the cubic formed from the 45 weight triples. The two coordinate actions of \(H\) have the same image as matrix groups, since transposing a root letter gives its opposite.

**Theorem.** There are \(277347807\) class vectors in \(V\). The point group \(D_v\) acts regularly on the \(2^{27}\) class vectors pairing to one with \(v\). Of the perpendicular class vectors, \(279007\) belong to \(X_v\), and the others are in fibers of size 1024, one such fiber over each of the 139503 marked elements of \(D_v\).

## 1. Three ranks on the 27-space

The cubic in the weight coordinates is a homogeneous polynomial, and preservation by the root letters in Cayley §4 holds as a formal identity by the cancellation proof there. Write \(d^\#\) for the vector of its first derivatives at \(d\), in dual coordinates. Its polarization is \(\tau(d,-,-)\) by the triple formula. Call the three ranks of a nonzero vector
\[
 \begin{array}{c|c}
       1 & d^\#=0\\
       2 & d^\#\ne0,\ f(d)=0\\
       3 & f(d)=1 .
 \end{array}
\]
They are disjoint since the Euler sum of coordinate times derivative is \(3f=f\), and the formal identity makes the derivative equivariant.

There is one \(H\)-orbit of each rank. Use \(d=(x,\xi,p)\) as in Cayley (5), \(f=xQ(p)+q_p(\xi)\). The derivative at the first coordinate is \(Q(p)\). If \(d^\#\ne0\), a permutation of weights in the group makes this derivative nonzero. Now use the shear in Cayley (2) to remove the spinor \(\xi\) and use the transitivity of \(\Omega(J)\) on norm-one vectors to take \(p\) to the sum of a coordinate hyperbolic pair. The remaining \(x\) is \(f(d)\). For a vanishing derivative, first move a nonzero coordinate of \(d\) into the ten-space, so \(p\ne0,\ Q(p)=0\). The spinor derivative is \(C_p\xi\), so \(\xi\) can again be removed by the shear. The remaining parameter derivative \(x\beta(p,-)\) forces \(x=0\). This gives rank one by transitivity on nonzero singular vectors. The block diagonal lifts of \(\Omega(J)\) used here preserve the alternating three-form, by the Clifford covariance of its mixed term, so belong to \(H\) by Cayley §3. Thus they also preserve the cubic.

The rank-one orbit is exactly \(\mathcal A\), since it contains \(t\). The ranks of the contraction of \(\tau\) at ranks one, two and three are respectively \(10,18,26\). For the last two, take \(\xi=0,\ Q(p)=1\). The spin block has rank sixteen, and the first and last summands contribute two when \(x=0\) and ten when \(x=1\).

### 1.1. Counts and evaluations

Write \(h_i\) for the orbit sizes and \(j_i\) for the counts of their members with \(x=1\). They are
\[
 \begin{array}{c|r|r|r}
     i& h_i&j_i&h_i-2j_i\\ \hline
     1&139503&65536&8431\\
     2&69193488&34537472&118544\\
     3&64884736&32505856&-126976 .
 \end{array}                                                            \tag{1}
\]
Here are details. At \(p=0\) exactly \(1+2295=2296\) rank-one vectors have \(x=1\) by the description in Cayley. At a nonzero singular \(p\) the 256 rank-one members are the transforms of \((0,0,p)\) by the shear, with the lift bit \(q_p\) on the eight-dimensional quotient by its radical. This is a plus form. Indeed one may transport \(p\) to an insertion operator by a block lift. Alternatively in the lifted description use the equation \(f(x,\xi,p)=xQ(p)+q_p(\xi)\) and its invariance to transport the zero counts on either spin parity, using the transposed matrix group for the dual. At an insertion coordinate the active monomials pair into four complementary pairs on the other four positions, with no individual square terms. The other eight positions are absent. Thus 120 of the 256 lifts have \(x=1\). For an explicit verification of transport of the lift bit itself, the block diagonal group acts transitively on nonzero singular \(p\) without changing \(x\), and preserves rank one. This gives \(j_1=2296+527\cdot120\).

For rank three there are \(496\) nonsingular choices of \(p\), each with \(2^{16}\) choices of \(\xi\) and one \(x\). At each of the 527 nonzero singular parameters there are \(120\cdot256\) choices for \(\xi\) and either \(x\). For \(j_3\) the nonsingular choices instead contribute \(32896\) each. To see this take \(p\) equal to the sum of matching insertion and deletion letters. The active pairs now give a hyperbolic sixteen-space, two blocks of complementary pairs according to absence or presence of that position in a monomial. Its number of zeros is \(2^{15}+2^7\). The rest of (1) follows by subtraction.

We will need the reverse evaluation test. The numbers of rank-one vectors taking value one on a fixed dual vector of ranks \(1,2,3\) are respectively
\[
                        65536,\qquad 69632,\qquad 69888 .               \tag{2}
\]
The first is \(j_1\). Take the other two representatives to be the sum of a hyperbolic pair and the same sum plus \(t\). Among the 527 singular nonzero parameters \(p\), exactly 272 evaluate to one on the pair sum. Indeed on the chosen pair exactly one entry must be one, and the remaining eight positions give 136 zeros. Thus the second number is \(272\cdot256\). The third is \(2296+255\cdot120+272\cdot136\) by the lift counts.

## 2. The tangent residues

The nonzero residues with class lifts in \(X_v\) are exactly the rank-one members of \(E\). Indeed for \(t\) a weight coordinate vector the quotient \((X_v\cap W_t)/\langle v\rangle\) is the image of contraction by \(t\) by Tensor (2). This is the ten-space in the dual coordinates. There are exactly 527 nonzero class residues there by [Movement (4)](Movement.md) and the second plus form. The ten-space contains 527 rank-one members and 496 of rank two by §1, and class residues are invariant under the full \(H\). Thus rank one occurs and rank two does not. Both lifts of every occurring residue are class vectors by the additions at \(v\).

Suppose a class vector \(z\) lies above the rank-three residue \(a\). We may take \(a=t+j+k\) in dual coordinates, with \(j,k\) a hyperbolic pair of coordinate vectors in the ten-space \(J\) at \(t\). The group \(P=D_v\cap D_z\) annihilates \(a\) and is invariant under its stabilizer \(H_a\), by adjusting a lift of any stabilizing element by \(D_v\) to fix \(z\). It contains no rank-one vector, since such a vector \(s\) would give \(z\in W_s\) over a residue of rank at most two by the calculation just made. We show that \(P=0\).

### 2.1. A stabilizer calculation

The subgroup fixing \(t,j,k\) contains the block diagonal \(\Omega_8^+(2)\) on the other four hyperbolic pairs of \(J\) and the corresponding spin actions. This follows from Cayley §3 as in §1. It fixes the three dual coordinate vectors too. Its decomposition on \(D\) has a trivial three-space \(\langle t,j,k\rangle\) and three simple eight-spaces. These are the natural eight-space and the two spin spaces, the latter from presence or absence of the spin index of \(j,k\).

Here are direct checks of simplicity and inequivalence in this assertion. The natural action is irreducible by transitivity and spanning of the singular vectors, and also of the norm-one vectors. For either spin parity the algebra of the group contains all even Clifford products. Indeed the differences of the plane shears give products of two perpendicular singular coordinates. For a paired coordinate product use a norm-one letter perpendicular to both, as in [Socle §1](Socle.md), expanding it as a sum of singular coordinates. Thus this algebra contains the individual bit projections, all monomial projections and all even replacements, giving full matrix units on each parity. For inequivalence compare common fixed-space dimensions under the plane shears on the insertion four-space. These are four on the natural space, one on even spin and four on odd spin, by the basis test that at most one position is missing. Interchange one pair of the hyperbolic coordinates and take the corresponding shear subgroup. The natural dimension stays four but the two spin dimensions exchange, since one Clifford symmetry implements this interchange. Hence all three simple modules are distinct.

If \(P\) has a nonzero projection to one of these eight-spaces, it contains that eight-space. For clarity take a minimal invariant subspace mapping onto the indicated simple module. Its kernel there is zero. Indeed the entire representation is a direct sum of simple modules, so each submodule has a complementary submodule, obtained by adding listed simple summands disjoint from it until the whole space is spanned. Intersecting such a complement to the kernel with the chosen subspace would otherwise contradict minimality. The resulting simple module projects trivially to the other summands by inequivalence. Each eight-space contains coordinate vectors, which are marked. Thus \(P\le\langle t,j,k\rangle\).

The weight permutations fixing the sum \(a\) induce all permutations of these three entries. For a pair \(j=P_2^-, k=M_{12}\) and \(t=P_1^+\) in Cayley's list, interchange indices 1 and 2 and reflect at \(\theta\) to exchange \(t,j\). Interchange the first hyperbolic pair of \(J\) and a second pair by the even coordinate operation in \(\Omega(J)\) to exchange \(j,k\) while fixing \(t\). All these operations fix the sum also on the dual. Since \(P\) annihilates \(a\), if it were nonzero it would contain \(t+j\). Take a nonzero singular \(r\) on the remaining four pairs. The product of the symmetries at \(j+k\) and \(j+k+r\) sends \(j\) to \(j+r\) and fixes \(j+k\). It fixes the corresponding dual sum as well since that functional equals \(\beta(j+k,-)\). Its block lift fixes \(a\), so \(r\in P\), a contradiction. This proves \(P=0\).

By the incidence identity of [Lift §1 (1)](Lift.md), whose annihilator equality uses incidence alone, \(X_v=X_z\). Take a class lift in \(X_v\) of the rank-one residue at the first coordinate \(t\). Adding it to \(z\) by the action at \(z\) gives a class vector over \(j+k\), of rank two, impossible. We have proved the assertion of §2, giving \(n_0=1+2\cdot139503=279007\) class vectors in \(X_v\).

## 3. The numerical bounds

In the map \(v^\perp\to D_v,\ p\mapsto(p,-)|_E\), each nonzero fiber has \(2^{27}\) singular vectors. As in [TenOrbit §2](TenOrbit.md) the orbit lengths modulo \(v\) of \(D_v\) in these fibers are the powers of two given by the contraction ranks. At rank three the only possible additional stabilizing element, the parameter itself, adds \(v\) by the norm equation since \(f=1\). Thus the class counts per fiber have the shape
\[
        N_1=2^{10}a,\quad N_2=2^{18}b,\quad N_3=2^{27}c,\qquad
            1\le a\le2^{17}-1,\quad 0\le b\le512,\quad c\in\{0,1\}.
\]
The bounds on \(a\) follow from the \(2^{11}\) members of \(W_t\) over its own marked parameter \(t\). They pair to one with \(v\) under the second pairing, and exactly half have second norm zero by adding \(v\).

Put \(n=|\mathcal O|\), \(r=n-2B\) where \(B\) counts the class vectors pairing to one with \(v\). The two-lift and square-sum argument of TenOrbit §3 gives
\[
        |r|\le 2^{28},\qquad
        r=n_0+\sum_i(h_i-2j_i)N_i,\qquad
        n=n_0+\sum_i(h_i+2j_i)N_i .                                    \tag{3}
\]
For the average take a class residue at the first coordinate in the dual. Also \(139503 n=2079|\mathcal T|\) by the incidence with the marked conjugates of \(t\), so \(99\mid n\).

If \(c=0\), all terms of \(r\) are nonnegative by (1). Thus \(b=0,\ 1\le a\le31\), since \(8431\cdot32>2^{18}\). We obtain
\[
                     n=279007+270575\cdot1024\, a .
\]
Modulo 99 the right side is \(25+74a\), so \(a=1\).

If \(c=1\), compare to every nonzero fiber being full. The sum of the last column of (1) is \(-1\), so
\[
    r=279007-2^{27}
          -8431\cdot1024\,d-118544\cdot2^{18}(512-b),\qquad
                          d=2^{17}-a\ge1.
\]
The bound in (3) forces \(b=512,\ d\le15\), using \(8431\cdot1024\cdot16>2^{27}+279007\). But
\[
        n=279007+(2^{28}-1)2^{27}-270575\cdot1024\,d
                       \equiv28+25d\pmod{99}
\]
would require \(d\equiv86\pmod{99}\), using \(2^{27}\equiv62\) and \(2^{28}\equiv25\) modulo 99. Thus \(c=0\) is the only case. It gives \(n=277347807,\ B=2^{27}\) and proves regularity by Tensor §2.

## 4. The point action

The nonzero occupied fibers have rank one and consist of a single orbit under \(D_v\), since their size 1024 is already attained modulo \(v\). In particular when \(p\) lies in one of those fibers, \(p+v\) does not. The four orbits at \(v\) consequently consist of \(v\), all other tangent class vectors, all points of those fibers together, and the opposites. For two distinct class vectors their sum is again a class vector exactly when they are incident, meaning each belongs to the other's \(X\)-space. Indeed the assertion on nonzero fibers treats perpendicular vectors outside \(X_v\), dual vectors sum to a nonsingular vector, and the addition group at \(v\) supplies both lifts inside \(X_v\).

Principal input [Cayley](Cayley.md) has SHA-256 **B2778CB5497781DFB73316C3A8CDC9FD5BF4D62893D35BAEB99B3B7D880424C6**. The numerical comparison uses independent counts in primal and dual coordinates. No transitivity on singular vectors of the full 56-space is assumed, and both possible values of the full-rank fiber count are included.
