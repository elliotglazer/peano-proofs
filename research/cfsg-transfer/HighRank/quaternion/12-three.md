# Characteristic three and commuting root groups

Use the hypotheses of 07-tori with \(q=r=3^f\), \(f\ge2\). Fix a split \(E\) as in [11-equal, §1](11-equal.md). In each \(J_i\) there are two opposed root groups, the two translation groups corresponding to \(R_i\). Use the same convention in \(K_i\) relative to \(V_i\). All references to roots below are to these twelve explicitly given groups.

**Conditional reduction.** Suppose there is at least one commuting pair of root groups at *different* letters. Then each root group at one letter commutes with exactly one of each opposed pair at each other letter. The relative signs are the ones below. The odd core of the centralizer of each root has order \(q^5\), derived subgroup that root, and center of order \(q^3\). The situation where no commuting pair at different letters occurs requires a separate argument.

## 1. Aligning the signs

The computation through (1) in 11-equal, including the direct product of the two actual projections, applies. In particular for a root \(U\) in the family \(K\) at \(i\), a root group at \(j\) commuting with \(U\) lies in
\[
                    B_j=C_{O(C_G(U))}(j)
\]
because \(i\) inverts the root at \(j\) and centralizes \(C_G(U)\) modulo its odd core. Each of \(J_j,K_j\) contributes either no root or one full root to \(B_j\). At most one choice is possible for either pair, since both would generate the rank-one factor and its central involution \(j\) inverts \(U\). The assertions are symmetric in the two families.

Write \((i,j,k)\) in a fixed cyclic order. Transport a choice of a plus sign in each family around these three positions by a lift of a three-cycle from 09-triality, §1. The cube of the lift lies in \(T\), so the signs are consistent. Use \(X_l^\pm\) for the two roots of \(J_l\), \(U_l^\pm\) for the roots of \(K_l\). Superscripts here select the two subgroups and never mean taking inverse elements.

An interchange \(s_i\in J_i\) at its torus negates the sign of \(X_i\) and preserves both \(K_i\) directions. On the other labels it exchanges \(j,k\), negating signs in the \(J\) family and preserving them in the \(K\) family. Indeed modulo \(T\) the three \(J\)-interchanges are the three transpositions of \(S_3\) and invert the chosen three-cycle, by 09-triality, §1. Thus the sign action at \(j,k\) follows from the one at \(i\). Here the cycle must be taken from this \(S_3\), as is possible. The \(K_i\) interchange has the signs reversed from those for \(s_i\), since their product inverts all the tori and exchanges all opposed directions.

Let \(c_K\) be \(+\) if \(U_i^+\) commutes with \(U_j^+\), \(-\) if it commutes with \(U_j^-\), and zero if neither. The same rule holds for every ordered pair of different letters by the permutations and simultaneous sign change. Define \(c_J\) in the same way. If there is a commuting pair between the two families, change the initial sign in one family if necessary to have
\[
      [U_i^+,X_j^+]=[U_i^+,X_k^-]=1
                  \quad\text{and their cyclic translates}.         \tag{1}
\]
All pairs with both signs reversed also commute, and these exhaust the cross-family commutations at different labels. This follows by transposition and the preceding uniqueness.

In fact the assumed commuting pair guarantees (1). Otherwise a family with an internal commuting pair, say \(K\), supplies the two \(K\)-roots and no \(J\)-roots in \(B_j,B_k\). Thus for \(O=O(C_G(U_i^+))\) the quotient \(O/U_i^+\) is a prime-field module of dimension \(2f\) of \(J_i\) on which \(i\) acts by minus one. It is the natural module by 08-parameters, §4. The element \(j\) acts by a scalar times the matrix \({\rm diag}(-1,1)\) in the split basis, by the commutant argument of 11-equal, §3. Thus the two \(j\)-eigenspaces \(B_j,B_k\) in the quotient are the two axes of this natural module. One is fixed by \(X_i^+\). This fixes the actual corresponding subgroup in \(O\) pointwise, since elements of \(B_j,B_k\) are inverted by \(i\) and each coset of \(U_i^+\) has a unique representative inverted by \(i\). Indeed \(U_i^+\) is central and fixed by \(i\), and squaring is bijective on it. This proves the claimed cross-family commutation.

## 2. Excluding the plus choices

If \(c_K=+\), then
\[
                       U_j^+ X_k^+
\]
is an abelian group by (1). It is normalized by both \(U_i^+\) and \(U_i^-\). In fact \(U_i^+\) centralizes \(U_j^+\), and \(U_i^+,X_k^+\) both centralize \(U_j^+\). Their commutator is in \(U_j^+\) by 11-equal, (1), applied to the odd core for that root. Similarly \(U_i^-\) centralizes \(X_k^+\), and both \(U_i^-,U_j^+\) centralize \(X_k^+\). Thus their commutator lies in \(X_k^+\). This proves the normalization.

But \(U_i^+,U_i^-\) generate \(K_i\), whose interchange carries \(U_j^+\) to \(U_k^-\). This cannot lie in the indicated product. In fact \(k\) inverts \(U_j^+\) and centralizes \(X_k^+\), so the fixed group of \(k\) on that product is \(X_k^+\), meeting \(U_k^-\) trivially. This contradiction excludes \(c_K=+\). Interchanging the families, and resetting one choice of sign to have (1), excludes \(c_J=+\) as well.

If \(c_K=0\), then \(O(C_G(U_i^+))/U_i^+\) is again a natural module, this time with axes the root groups \(X_j^+,X_k^-\) by (1). As at the end of §1 this forces an internal commuting pair in the \(J\)-family. Hence \(c_J=-\) in this case, and likewise with the families exchanged. It remains to rule out the simultaneous values \(-,0\).

## 3. Excluding the last zero by the full torus

Suppose \(c_K=-,\ c_J=0\). Set \(O=O(C_G(U_i^+))\), \(V=O/U_i^+\). By the preceding sections, \(V\) is the direct sum of the four root spaces
\[
                         U_j^-,\ U_k^-,\ X_j^+,\ X_k^- .           \tag{2}
\]
These are simple, pairwise inequivalent modules for the full \(T\) over the prime field. Indeed each root admits all multipliers by 07-tori. The letter \(j\) distinguishes the two groups at \(j\) from those at \(k\). Within the pair at \(j\), the torus \(R_j\) acts by all squares on \(X_j^+\) and trivially on \(U_j^-\). The same applies at \(k\).

The commutator map
\[
                         V\times V\longrightarrow U_i^+
\]
pairs the two \(U\)-spaces nontrivially, and likewise the two \(X\)-spaces. This is exactly \(c_K=-\) and \(c_J=0\) applied to (2). All cross pairs commute by (1) and by commutation of the factors at a single label. The two nonzero pairings have zero radicals on each side, since any such radical is \(T\)-invariant in that simple space. In particular the two blocks of two coordinates each are exact orthogonal complements for this **group-valued** alternating form.

We show \(V\) is semisimple under \(J_i\). If it is simple under \(J_i T\), the sum of its simple \(J_i\)-submodules is nonzero and invariant under \(J_i T\) by normality. Hence the sum is full and semisimplicity follows. Otherwise a proper nonzero \(J_i T\)-submodule must be one of the two blocks. Indeed all \(T\)-submodules are sums of the four inequivalent constituents, and the interchange in \(J_i\) swaps the two coordinates within each block. Its orthogonal complement is the other block, also invariant under \(J_i\) by commutator equivariance. A block of dimension \(2f\) with central minus action is simple and natural for \(J_i\) by 08-parameters, §4. This proves semisimplicity also in the latter case.

The simple factors of \(V\) for \(J_i\) are two natural prime-field modules. In the orbit formula of 08-parameters, §4 a block product \(D=4\) with odd digit sum cannot occur in base three, since a digit three is unavailable and two digits one have even sum. The only other value at most \(4f\) besides \(2f\) is \(8f/3\), leaving insufficient dimension for another factor. Thus \(C_V(X_i^+)\) has dimension \(2f\). It is \(T\)-stable, hence is the sum of exactly two spaces in (2). At most one of \(U_j^-,U_k^-\) centralizes \(X_i^+\) by (1). As at the end of §1, fixedness modulo \(U_i^+\) lifts to true fixedness for these spaces. Thus \(X_i^+\) centralizes an \(X\)-space in (2), contradicting \(c_J=0\).

Exchanging the families proves
\[
                               c_K=c_J=- .                         \tag{3}
\]
This argument uses the full torus, rather than assuming a self-extension of natural prime-field modules splits. Over the prime field the Frobenius companions of a simple factor could interact in extensions.

## 4. The resulting radical

For \(O=O(C_G(U_i^+))\) the four root spaces of \(V\) are still as in (2). By (3) the only nontrivial pairing between them is the \(U\)-pairing. It is nondegenerate on its two inputs by the torus argument. Its image generates \(U_i^+\) by \(T\)-equivariance and simplicity of that root space. Thus
\[
              O'=U_i^+,\qquad Z(O)=U_i^+ X_j^+ X_k^-,
              \qquad |O|=q^5 .
\]
The exponent is three by the class-two formula. The radical \(Z(O)/U_i^+\) and the quotient \(O/Z(O)\) are natural \(J_i\)-modules over the prime field, of dimension \(2f\) each. This holds also with families exchanged. The condition used at the outset, occurrence of one commuting pair, remains explicit.
