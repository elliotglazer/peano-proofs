# The two opposite cubic charts give the 56-dimensional action

Use [Cayley](Cayley.md) and [CubicOrbit](CubicOrbit.md) in the width-twenty-eight case. The ambient group here is still \(G\). We are identifying \(\Gamma=\Gamma_x=M_x/Q_x\) on \(V=Q_x/\langle x\rangle\).

**Theorem.** The group \(\Gamma\) on \(V\) is exactly the v2 binary 56-dimensional matrix group of type \(E_7\). For every pair of opposite class vectors \(v,u\) we have \(\Gamma=\langle D_v,D_u\rangle\). The action on the class vectors is primitive. The marked members of a point group are root involutions in this matrix group.

## 1. The two charts

By [Opposites](Opposites.md) and the maximal singularity of \(X_v,X_u\) we have
\[
          V=\langle v\rangle\oplus E\oplus D\oplus\langle u\rangle,
        \qquad E=X_v\cap u^\perp,\qquad D=X_u\cap v^\perp .
\]
Here \(E,D\) are in perfect duality. Use the action of \(D_v\) on \(X_v\) to identify the point group with \(D\), writing \(h_t\) for the member of parameter \(t\). Use the corresponding notation \(k_s\in D_u\) for \(s\in E\). By regularity on opposites from CubicOrbit we have
\[
              \Gamma_v=D_v\rtimes H,\qquad H=\Gamma_{v,u}.
\]
Use the 27 coordinates of Cayley for \(D\) and dual coordinates for \(E\). On either space \(H\) has the same image, since the transpose of each elementary root matrix is its opposite. Let \(f\) be the cubic of 45 triples in either coordinate list, and write \(t^\#\) for its gradient at \(t\), in the opposite list. Write \(T(t,d)\) for the polarization of this gradient.

We claim that
\[
 \begin{aligned}
      h_t v&=v, & h_t e&=e+\langle e,t\rangle v  &&(e\in E),\\
      h_t u&=u+t+t^\#+f(t)v,\qquad &
      h_t d&=d+T(t,d)+\langle t^\#,d\rangle v &&(d\in D). 
 \end{aligned}                                                          \tag{1}
\]
The formula for \(k_s\) interchanges \(v,u\) and \(E,D\).

In fact [Tensor (2)](Tensor.md) gives these formulas with \(t^\#\) replaced by some \(c(t)\in E\) with the same polarization. This follows by writing \(a_t=t+c(t)\) there, using the opposite complementary spaces. The difference \(c(t)+t^\#\) is linear and \(H\)-equivariant. The stabilizer of a weight vector \(t\) in \(H\) has no nonzero fixed vector in \(E\). For the distinguished coordinate this follows directly from Cayley (2). A fixed functional vanishes on the first coordinate by the commutator pairing, then on the spin summand since \(C_p\) is invertible at a norm-one \(p\), and on the ten-space by the block orthogonal group. The latter has no fixed vector since the nonzero singular vectors and also the norm-one vectors are nontrivial orbits. All weight vectors are conjugate and span, proving (1).

We must still identify the rank tests at the other end. For \(t\) of rank one in \(D\), (1) gives \(h_tu=u+t\in X_u\) a class vector. Hence \(t\) itself is a class vector by the two lifts at \(u\). Their number gives **all** class residues at \(u\) by CubicOrbit §2. A nonzero vector in \(E\) is now assigned the same rank in the native chart at \(u\) and in the displayed coordinates by evaluating it on this common rank-one set. Indeed CubicOrbit (2) gives the three distinct counts \(65536,69632,69888\). Thus \(f_u=f\) on \(E\), since the norm-one test for the cubic is rank three. Repeating the equivariant linear difference argument proves the opposite formulas. This step identifies the two cubics without a prior choice of isomorphism between two independently constructed weight lists.

## 2. Generation and point orbits

Let \(L=\langle D_v,D_u\rangle\). Take \(t\) to be the sum of the three coordinates of any one triple in Cayley §4. The vector \(s=t^\#\) has the same three coordinates in the opposite list and \(s^\#=t\), since any two entries of such a triple have just one completion. Both cubics are one. Thus \(k_s v=h_t u\), taking \(v\) to \(u\) under \(L\).

The orbit of \(v\) contains all opposites by \(D_v\). For any rank-one \(s\in E\) it contains \(v+s\) by \(k_s\), hence \(s\) by a suitable \(h_t\). This fills \(X_v\) on class vectors. Reversing the points gives all rank-one vectors of \(D\), and \(D_v\) fills each of their fibers by CubicOrbit §4. We have proved transitivity on the class vectors. Therefore \(L\) contains every point group and is normal in \(\Gamma\). Simplicity of \(\Gamma\) from [Socle](Socle.md), as used in Cayley §1, proves equality.

For primitivity call two distinct class vectors adjacent when their sum is a class vector, equivalently when each lies in the other's tangent space by CubicOrbit §4. Each of the three nontrivial orbits of \(\Gamma_v\) contains two adjacent members.

* In \(X_v\) take \(s,v+s\) with \(s\) of rank one in \(E\).
* In a nonzero perpendicular fiber take \(d_i,h_{d_j}d_i=d_i+e_k\), where \(i,j,k\) are a triple and \(d_i,e_i\) denote corresponding coordinate vectors of \(D,E\).
* In the opposite orbit take \(u,u+d_i\).

The adjacency graph is connected. For the same triple, \(v,e_k,d_i,u\) is a path and represents all four orbits at \(v\). In any nontrivial invariant equivalence relation the class of \(v\) contains one of the three whole orbits, so some adjacent pair is identified. Transitivity on ordered adjacent pairs then gives a single equivalence class, proving primitivity.

## 3. The v2 matrix row

Write \(\mathcal B=\{P_i^\pm,M_{ij}\}\) for the 27 weights of Cayley §4. Enlarge their Euclidean space by a perpendicular vector \(\omega\) of square length \(3/2\). To the 72 roots of [E6Matrices (2)](E6Matrices.md) add the 54 roots
\[
                   \pm r_b,\qquad r_b=b+\tfrac23\omega,\qquad b\in\mathcal B .
\]
These are the roots of the v2 \(E_7\) diagram. Indeed \(r_{P_6^-}\) has pairing \(-1\) with the simple root at node 5 and zero with the other five, giving the extra node 6. The old Weyl group transports this new root to every \(r_b\). For distinct \(b,c\), the pairing of \(b,c\) is \(1/3\) if their difference is a root and \(-2/3\) if they form part of a triple. To check this take \(b=P_1^+\) by transitivity. These alternatives give respectively the sixteen spin and ten hyperbolic positions of Cayley §4. Thus at pairing one of \(r_b,r_c\) their difference is an old root, and at pairing zero they are orthogonal. Conversely for an old root \(\alpha\) with \((\alpha,r_b)=1\), \(r_b-\alpha=r_{b-\alpha}\), since \(b-\alpha\) is the reflected weight. Negatives and the fixed roots now show closure of the whole list.

The 56 weights are
\[
              \pm\omega,\qquad \pm m_b,\qquad m_b=b-\tfrac13\omega .
\]
The vector \(\omega\) has fundamental coordinate one at node 6 alone. Reflection in \(r_b\) exchanges \(-\omega,m_b\) and \(-m_b,\omega\). For every triple \(b,c,d\) it exchanges \(m_c,-m_d\), and these are all its other exchanges by the pairing test. Hence the list is stable and transitive. Match
\[
         v\leftrightarrow\omega,\quad u\leftrightarrow-\omega,\quad
           d_b\leftrightarrow m_b,\quad e_b\leftrightarrow-m_b .
\]
In the binary v2 row a root letter adds the weight shift at each pairing \(-1\), by [E7Closure §1](E7Closure.md). Thus \(X_{r_b}=h_{d_b}\), \(X_{-r_b}=k_{e_b}\) by (1), including exactly the terms from triples through \(b\). The old letters act in \(H\) as in Cayley, on \(D\) and dually on \(E\), fixing the two extremal coordinates. This proves both inclusions, since §2 gives generation by the opposite point groups and the fixed matrix group is generated by the binary root letters by E7Closure §1. The input there consists only of triangular coordinates, the integral carrier and the letter formulas. None of its hypotheses on an ambient group of width sixteen is required.

The weight positions are all class vectors. At a weight position \(a\), \(X_a\) is spanned by \(a\) and the positions of pairing \(1/2\) with its weight. This follows at \(\omega\) by the first chart and at all other positions by Weyl permutations. The group \(H\) acts transitively on the marked members of \(D_v\), and these include every \(h_{d_b}\). Consequently these members, and all their point conjugates, are root involutions in the stated matrix model.

## 4. Checks

The two counts used above are the 139503 rank-one vectors in each 27-space and the 1024 class vectors per occupied nonzero perpendicular fiber. Only the first count enters identification of the reverse cubic. Regularity on the \(2^{27}\) opposites is used at the splitting of the point stabilizer. The choice of sections in Cayley does not require a field automorphism or a choice of signs in (1). The weight pairing in §3 is a rational Euclidean pairing before reduction of the root matrices, distinct from the binary polar pairing on \(V\).

Principal SHA-256 values are [CubicOrbit](CubicOrbit.md), **EAD1B34FD3D207B6546FAE372EC8E4865B8AF8171E41E02B9B6A012E4E8CBFB4**, and [E7Closure](E7Closure.md), **F256DFAC89D405B4AC0445648EE0EE53A7384368ADE7D86622DF925C71E7F456**. The theorem concerns the quotient \(\Gamma_x\), leaving the ambient fusion and recognition steps.
