# An odd group moving a binary module to an opposite

This gives a common end to the natural, deleted and solvable block calculations above a Sylow subgroup with a large odd normalizer. It works with any transitive number of equal coordinates. In particular it does not require an involution transporting one block to a second.

Let \(G,H,T,P,p\) satisfy [StrongSolvable](StrongSolvable.md), including its (1). We use only that \(p\) is odd, \(P\le N_H(T)\) is elementary abelian of rank at least three, and (1) holds. Suppose \(T\le X\nleq H\) and write \(R=O_2(X),\ W=T/R\). Assume

* \(X=LT\) for some \(L\le X\), and \(1\ne U\le\Omega_1 Z(R)\) is \(T\)-invariant with \([R,L]\le U\).
* For a \(T\)-invariant subgroup \(U_0\le U\) the action of \(W\) on \(\overline U=U/U_0\) is faithful. In coordinates
  \[
                           \overline U=\bigoplus_{i\in I} F^2
  \]
  over the field of order \(q=2^f,\ f\ge1\), it permutes the summands transitively by semilinear isomorphisms. The set \(I\) is nonempty. The group \(W\) contains the full independent shear group \(E_*\), acting by
  \[
              (a_i,b_i)\longmapsto (a_i+t_i b_i,b_i)
                            \qquad((t_i)_{i\in I}\in F^I).
  \]

**Theorem.** These assumptions are inconsistent.

## 1. Normal quadratic subgroups in the coordinates

Let \(1\ne E\triangleleft W\) be elementary abelian and quadratic on \(U\), meaning \([U,E,E]=1\). It is quadratic also on \(\overline U\). A member \(e\in E\) cannot interchange coordinates. Otherwise take a nonidentity shear \(r\) supported on one moved coordinate. The member \(ee^r\) of \(E\) acts separately and nontrivially on that coordinate and on its mate, as a product of \(r\) and its conjugate by \(e\). Thus its displacement contains a nonzero vector on the first coordinate alone, impossible since this vector must be fixed by \(e\).

On each coordinate the image \(E_i\) is nontrivial by normality and transitivity. It is normalized by the full shear group there. If it contained an operation \(g\) with nontrivial field part \(\tau\), its displacements would span the whole plane over \(F\). Otherwise a nonzero \(F\)-linear functional \(\alpha\) would have \(\alpha g=\alpha\), giving \(\tau(c)\alpha(u)=c\alpha(u)\) for all \(c,u\). Thus every \(F\)-linear member of \(E_i\) would be the identity by quadraticity. Commutators with shears are \(F\)-linear members of \(E_i\), so \(g\) would centralize every shear. Commuting with the displacements \(cD\) for all \(c\in F\), with \(D\) a single nonzero shear displacement, forces \(\tau(c)=c\), a contradiction.

The linear part of a coordinate stabilizer in \(W\) is a 2-subgroup of \(\mathrm{GL}_2(q)\) containing the full shears, hence consists exactly of those shears by order. It follows that \(E\le E_*\). Each projection fixes precisely the first field line pointwise, so
\[
         d_U(E)\ge d_{\overline U}(E)= f|I|\ge r_2(E),\qquad
         d_U(E)=r_2(E)\ \Longrightarrow\ E=E_* .                   \tag{1}
\]
In equality, \(C_U(E)\) is exactly the preimage of the sum of the fixed lines. We also have \(C_W(E_*)=E_*\). Indeed a centralizer element preserves every summand by the supports of the shears and is linear there by the same commutation test. The linear 2-part just computed finishes the assertion.

## 2. Opposite actions

For every plane \(P'\le P\) there is an \(x\in P'\) with \([U,U^x]\ne1\). If not, all those \(U^x\) would lie in \(C_T(U)=R\), by faithfulness. Their join would be normalized by \(P'\) and \(T\), and by \(L\) since \([R,L]\le U\). Its normalizer would then contradict (1) of StrongSolvable. Thus
\[
              P_*=\langle x\in P:[U,U^x]\ne1\rangle
                        \quad\text{has rank at least two}.           \tag{2}
\]
Indeed any complement in \(P\) has rank at most one.

Fix such an \(x\), put \(V=U^x\), and compare the actions of \(V\) on \(U\) and \(U\) on \(V\). As both groups are normal in \(T\), \([U,V]\le U\cap V\). Hence the image \(E=VR/R\) is elementary normal in \(W\) and quadratic on \(U\), and the same holds in the reverse direction with core \(R^x\). Both images are nonidentity. Put
\[
              a=\log_2 |V:V\cap R|,\qquad b=\log_2 |U:U\cap R^x| .
\]
Since \(C_T(V)=R^x\), the first fixed codimension is \(b\). The second is \(a\). Applying (1) in both directions gives \(b\ge a\ge b\). Both images are therefore full shear groups in their respective coordinates.

Let \(T_*\) be the preimage of \(E_*\) in \(T\) and put \(K=R\cap R^x\). We have
\[
                T_* = R V=R R^x=R^x U=T_*^x,\qquad
                        R=U K,\quad R^x=V K.                        \tag{3}
\]
In fact \(R^x\) centralizes \(V\), so its image in \(W\) centralizes \(E_*\), hence is contained in \(E_*\). The reverse inclusion of cores in the opposite preimages follows the same way. Intersect the two product formulas with each core to get the last two equalities.

Because \(U\) is central elementary in \(R\) and \(V\) is central elementary in \(R^x\), their square subgroups satisfy
\[
                            R^2=K^2=(R^x)^2 .                        \tag{4}
\]
This works for every \(x\) in the generating set of (2), even though \(K\) may depend on \(x\). Thus \(P_*\) normalizes \(R^2\), which is normal in \(X\). By (1) of StrongSolvable, \(R^2=1\). In particular both cores in (3) are elementary abelian and \(K\le Z(T_*)\).

## 3. Only two choices

On \(T_*/K=(R/K)\times(R^x/K)\) identify the first factor with \(F^I\) via the second coordinates \(b_i\) in \(\overline U\). This uses \(U\cap K=C_U(E_*)\) and equality in (1). Identify the second factor with \(F^I\) by its shear parameters \(t_i\) acting on \(\overline U\). The group \(T\) permutes the two families of coordinates by the same permutation of \(I\). On the first family this follows from the action on \(\overline U\) and preservation of the fixed lines. On the second family it follows by conjugating the shears and observing their supports. Here \(E_*\triangleleft W\) also follows from \(E=E_*\).

For \(u\in U,\ v\in V,\ k\in K\) the square of \(uvk\) is \([u,v]\), which has first coordinates \(t_i b_i\) in \(\overline U\). Therefore, for any elementary abelian subgroup of \(T_*\), its projection to each pair \((b_i,t_i)\) lies in the union of the two axes. Being additive it lies in one axis. If the subgroup is \(T\)-normal then transitivity forces the same choice at every coordinate whenever some projected vector is nonzero. Hence each such subgroup lies in \(R\) or in \(R^x\).

The two cores \(R,R^x\) are thus the only maximal members of the family of \(T\)-normal elementary subgroups of \(T_*\). They are distinct by \([U,V]\ne1\). But \(x\) normalizes \(T,T_*\) and sends \(R\) to \(R^x\), impossible for an element of odd order. This proves the theorem.

## 4. Applications and boundaries

The argument applies at the conclusion of [StrongSolvable §4](StrongSolvable.md), after taking the normal closure of the odd generator and obtaining \([R,\widehat K]\le U\) as in its §5. Use \(L=\widehat K,\ U_0=1,\ q=2\) and the signed planes. This gives an alternative to the final argument by the coordinate centres in that paper.

In a natural \(\mathrm{SL}_2(q)\) block, use the module modulo its fixed subspace. In a deleted \(S_5\) block take the first four binary coordinates, the fifth given by parity. Each of the two disjoint pairs is a binary plane on which its transposition is a shear in an adapted basis. The regular four interchanges the pairs. To apply the theorem one must establish the independent transpositions in \(W\), the action on the actual \(U\), and \([R,L]\le U\). The mere occurrence of a socle with that name does not supply them.

No choice of a square root of \(x\), or assumption that \(x\) interchanges the initial modules \(U,V\), occurs above. The equalities of ranks and of square subgroups come from using the two images separately. All products, intersections, conjugations and coordinate operations use only the given finite data.
