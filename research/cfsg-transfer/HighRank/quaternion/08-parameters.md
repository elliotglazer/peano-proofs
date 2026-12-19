# The field sizes and the module in a root centralizer

Use the hypotheses of [07-tori](07-tori.md), including \(q\ge r\ge5\) odd and both true lifts.

**Theorem.** Either \(q=r\) or \(q=r^3\). In the second case write \(r=p^h\), choose the split four-group of 07-tori, §3, and let \(U=U_0\le K_i\) be its first root group. Put \(O=O(C_G(U))\). Then
\[
   |O|=r^9,\qquad Z(O)=O'=U,\qquad
   O\text{ has exponent }p.
\]
The module \(O/U\) for \(J_i={\rm SL}_2(q)\) is irreducible over the prime field. After extending scalars to \(\mathbb F_q\) it is a direct sum of the \(h\) distinct Frobenius conjugates of
\[
                   W\otimes W^{(r)}\otimes W^{(r^2)},               \tag{1}
\]
where \(W\) is the natural two-dimensional module and a parenthesized exponent raises each matrix entry to that power.

## 1. Centralizing the first root group

Assume \(q>r\). Use \(\delta=1\) in 07-tori. Thus \(b=r-1,\ a=q-\epsilon\eta>b\). We have the projective linear section of degree three and \(U,U_1,U_2\) there, with
\[
   U\le K_i,\quad U_1\le K_j,\quad U_2\le K_k,\qquad
                     [U,U_1]=[U,U_2]=1.                           \tag{2}
\]
Each letter \(i,j,k\) centralizes its own group and inverts the other two.

Write \(C=C_G(U)\). In the projective semilinear group on the \(K_i\) side the centralizer of the translations on \(\mathbb F_r\) consists of translations. Indeed it fixes their unique common fixed point, and for \(x\mapsto c x^\sigma+d\) to commute with every translation one needs \(c y^\sigma=y\) for all \(y\), hence \(c=1\) and \(\sigma=1\). Thus
\[
                J_i U\le H_i\cap C,\qquad
         (H_i\cap C)/(J_i U)\ \text{embeds in the odd field
                    group on }J_i .
\]
Here the determinant signs agree and the kernel of the two projective actions is contained in \(J_i\). A Sylow \(2\)-subgroup of \(J_i\) is therefore Sylow in \(H_i\cap C\), and in \(C\) by normalizer growth using its unique involution \(i\). Hence \(i\) is isolated in \(C\). By r01:isolated,
\[
                  C=O\cdot(H_i\cap C),\qquad [i,C]\le O .
\]

We have \(C_O(i)=U\). Indeed \(U\) is central in \(C\). Conversely \(C_O(i)\) is normal in \(H_i\cap C\) and centralizes its normal \(J_i\) by trivial intersection. The remaining action on \(K_i\) is by translations, so after removing the member of \(U\) the only possibility is \(1\) or \(i\). Oddness gives the claim.

The action of \(i\) on \(O/U\) is fixed-point-free by odd fibers. Consequently it is inversion and \(O/U\) is abelian. To see this use surjectivity of \(x\mapsto x^{-1}x^i\) by injectivity. Write
\[
                B_j=C_O(j),\qquad B_k=C_O(k).
\]
The four-group \(E\) normalizes \(U\) and \(O\). Each displayed group embeds in \(O/U\), as \(j,k\) invert \(U\). Their images are the respective fixed groups by odd fibers, and these are the fixed and inverted subgroups of \(j\) on the odd abelian group \(O/U\). Thus
\[
 O/U=(B_jU/U)\times(B_kU/U),\qquad
           i\text{ inverts }B_j,B_k,\qquad U_1\le B_j,\ U_2\le B_k. \tag{3}
\]
For the inclusions use (2) and the fact that \(i\) inverts both groups and acts trivially on \(C/O\). An interchange from \(J_i\) centralizes \(U\) and exchanges \(B_j,B_k\).

## 2. The two abelian sections

Because \(i\in H_j\) inverts \(B_j\), we have \(B_j=[B_j,i]\le H_j'\le J_j K_j\), the last quotient being abelian. The odd abelian group \(B_j\) can be lifted into the direct product \(J_j\times K_j\) through its central kernel of order two. Indeed the preimage has a normal odd complement by central Sylow transfer, equivalently each element has a unique lift of odd order in its coset. The lift is invariant under every automorphism of the direct product preserving the given preimage.

The projection to \(K_j\) is \(U_1\), since the latter already occurs in \(B_j\) and centralizing its translations in \({\rm SL}_2(r)\) leaves only translations up to the center. We can therefore remove these coordinates to write
\[
                B_j=X_j\times U_1,\qquad X_j=B_j\cap J_j.
\]
The group \(R_i\) of 07-tori centralizes \(U\) and normalizes \(B_j\). It acts on \(J_j\) as the full projective torus of order \(a\), faithfully, and its involution \(i\) inverts \(X_j\).

If \(X_j\ne1\), no element of \(X_j\) can be nontrivial semisimple. Otherwise its two eigenlines are preserved as a pair by \(R_i\), because the abelian \(X_j\) is diagonal there and has a nonscalar member. The square of a projective torus generator has order \(a/2>2\), since \(a>b\ge4\). It fixes these lines individually. The generator commutes with its square and therefore fixes the lines individually too, as exchanging them would invert that square. Thus \(i\) centralizes \(X_j\), impossible. All nonidentity elements of \(X_j\) must instead be unipotent, since they have odd order. They have one common fixed line by commutation. This line is fixed by the full torus \(R_i\), which must therefore be split. The torus acts on the translations fixing that line by all multipliers, so \(X_j\) is a full root group of order \(q\).

Consequently the options for \(X_j,X_k\) are simultaneous triviality or simultaneous full root groups. The latter requires \(a=q-1\). The isomorphism by interchange in \(J_i\) respects both families of factors.

## 3. The characteristic and the extension degree

Write \(r=p^h\) with \(p\) prime. Suppose \(q\) has characteristic different from \(p\). The \(p\)-part of \(O/U\) is then an elementary abelian group of order \(r^2\) by §§1–2. On this prime-field module for \(J_i\), the central involution \(i\) acts by minus one. The upper translations of \({\rm SL}_2(q)\) cannot act trivially since their conjugates generate the group by elementary elimination. Over a finite extension splitting these translations there is a nonprincipal weight. Diagonal elements of determinant one send it through \((q-1)/2\) distinct weights, since a nontrivial scalar on the additive group fixes no nonprincipal weight. Thus
\[
                 2h\ge(q-1)/2,
\]
whereas \(q-1\ge r+1>4h\). The last inequality follows from \(p^h+1>4h\) for \(p\ge5\) or \(p=3,h\ge2\), beginning with \(h=1,2\) respectively and multiplying the power by at least three. This contradiction proves \(q=p^f\) with \(f>h\).

For clarity we give the module calculation needed next. It will show, before using the divisibility of the two field degrees, that any nonzero prime-field module on which \(-I\) acts by minus one has dimension at least \(2f\). By (3), \(O/U\) is now a nonzero such module of dimension \(2h\) or \(2h+2f\). The bound forces the second possibility, so \(a=q-1\) and \(\epsilon=\eta\).

By 07-tori, §3,
\[
                            p^h-1\mid 3(p^f-1).
\]
Putting \(g=(f,h)\) and using the Euclidean identity for powers gives \((p^h-1)/(p^g-1)\mid3\). For \(g<h\) the quotient is at least \(p^g+1>3\). Hence \(h\mid f\). Write \(f=e h\). The integer \(e\) is odd. If it were even, \(q\equiv1\bmod4\) and
\((q-1)_2\ge(r-1)_2(r+1)_2>(r-\eta)_2\),
contradicting the equality of the large two-parts. Thus \(e\ge3\), and
\[
               2f<\dim_{\mathbb F_p}(O/U)=2f+2h\le 8f/3.          \tag{4}
\]

## 4. Small modules for a special linear group

Here is a direct proof of the needed finite-field assertions, adapting the argument for projective modules in [the defining-prime calculation, §§2–3](../../RankResearch/wc-sd-module.md). It treats both signs on the center.

For \(0\le t\le q-1\) write \(t=\sum_{a=0}^{f-1} t_a p^a\), \(0\le t_a<p\). Over \(\mathbb F_q\) take the tensor product
\[
                 M(t)=\bigotimes_{a=0}^{f-1}
                    (\operatorname{Sym}^{t_a}W)^{(p^a)} .
\]
With column variables \(X,Y\), a basis is indexed by \(u=\sum u_a p^a\) with \(0\le u_a\le t_a\), using in each position \(X^{t_a-u_a}Y^{u_a}\). The upper translation of parameter \(c\) adds \(c^{p^a}X\) to \(Y\) in that position. The coefficient at the all-\(X\) vector in the translate of basis element \(u\) is \(c^u\). The distinct powers of degree at most \(q-1\) are linearly independent as functions on the field. Hence the fixed space of all upper translations is the all-\(X\) line. The lower translates of this line span every basis element by the same independence and the nonzero factors \(\prod_a\binom{t_a}{u_a}\).

Any nonzero submodule has a nonzero fixed vector for the upper translations, by taking a central element of order \(p\) in a \(p\)-group, restricting to the kernel of that element minus the identity, and continuing in the quotient. Thus the displayed modules are absolutely simple. On their fixed lines \({\rm diag}(c,c^{-1})\) acts by \(c^t\), distinguishing the modules except the two endpoints \(0,q-1\), distinguished by dimensions \(1,q\).

For completeness, the traces of distinct absolutely simple modules over a common field are linearly independent *in that characteristic*. For a finite family \(M_a\), take the direct sum of \(\dim M_a\) copies of each and the vector listing a basis in each block. Its group translates span the direct sum. Otherwise a simple quotient of the quotient by the span gives a nonzero map killing that vector. Such a map to a simple module is a scalar combination of the coordinate maps in one block by Schur's lemma, contradicting linear independence of the basis. Thus linear combinations of the group actions realize every matrix unit in one chosen block, with all other blocks zero. This proves trace independence. The scalar commutant suffices for this proof and itself implies absolute simplicity by the resulting full matrix algebra.

The traces in characteristic \(p\) depend only on the \(p'\)-part of an element by the commuting unipotent part on each eigenspace. There are exactly \(q\) possible \(p'\)-classes in \({\rm SL}_2(q)\). For traces other than \(2,-2\) the characteristic polynomial has distinct roots and determines the class by conjugacy in the general linear group with determinant adjustment via the split centralizer or the norm. Such polynomials all occur by their companion matrices. For the two exceptional traces the \(p'\)-elements are \(I,-I\). Thus the \(q\) displayed modules exhaust the absolute list.

This argument requires only finite extensions. If a simple module over \(\mathbb F_q\) lacks scalar commutant, adjoin a root of the characteristic polynomial of a nonscalar commuting endomorphism and take a simple submodule of its nonzero proper eigenspace. Iterate with strictly smaller dimension. At a scalar commutant the resulting module must be one of the displayed ones after extension. A nonzero map from that displayed module into the preceding module over the enlarged field descends by linear equations, giving an isomorphism by simplicity over the preceding field. Repeating proves completeness already over \(\mathbb F_q\).

For a simple module over \(\mathbb F_p\), extension to \(\mathbb F_q\) is a direct sum of simples in a single orbit of coefficient Frobenius, possibly with repetition. The sum of all simple submodules is nonzero and Frobenius stable, and so descends by uniqueness of reduced row echelon form in a prime-field basis. It is the whole module, hence a direct sum by successively taking simple summands disjoint from the sum already taken. The sum of each orbit of isotypic components likewise descends, proving the assertion. Frobenius permutes the labels by cyclic rotation of the digits, directly from the tensor formula.

Now assume the central action is minus one. Thus \(t\) and its digit sum are odd. Let the period of the digits be \(d\mid f\) and put \(c=f/d\). The \(c\) equal blocks in the period decomposition have odd digit sum and \(c\) is odd. For one block write \(D=\prod_{0\le a<d}(t_a+1)\). Then \(D\) is an even integer at least two. The orbit of the absolute simple alone contributes dimension
\[
                          dD^c=fD^c/c.                            \tag{5}
\]
For \(c=1\) the minimum is \(2f\) and the next possibility is at least \(4f\). For \(c\ge3\) the minimum is \(8f/3\), attained only when \(c=3,D=2\), since \(2^c/c\) increases for integer \(c\ge2\). This proves the promised lower bound for every module by taking a simple factor.

Applying (5) to (4), two composition factors or two repetitions are impossible. The dimension is strictly greater than \(2f\), forcing \(c=3,D=2\), and the dimension is exactly \(8f/3\). Comparison with \(2f+2h\) yields \(f=3h\). The unique nonzero digit in each block of \(h\) positions equals one, giving exactly (1) up to rotation. This proves also the irreducibility of \(O/U\).

## 5. The group above the module

We have \([O,O]\le U\le Z(O)\). The elementary matrices in positions \((i,k)\) and \((j,i)\) in the group of 07-tori, §3 have commutators filling the root group in position \((j,k)\). By (2)–(3) their chosen lifts are in \(O\), and \(U\) maps injectively to the indicated root group. Thus \([U_1,U_2]=U\). In particular the commutator pairing
\[
                (O/U)\times(O/U)\longrightarrow U
\]
is nonzero. Its radical is a \(J_i\)-submodule, since \(J_i\) normalizes \(O\) and centralizes \(U\). By irreducibility the radical is zero, proving \(Z(O)=O'=U\). The order formula follows from (4) and \(f=3h\). The group is generated by \(U,B_j,B_k\), all of exponent \(p\). The class-two power formula gives exponent \(p\) since \(p\) divides \(\binom p2\). This proves the theorem.

The module argument works at \(p=3\), including the case \(r=9\), and makes no assertion of a characteristic-zero lift of the module. The simple-module list has \(q\) entries with dimensions at most \(q\), and in the descent step each adjoining degree is bounded by the current dimension and each step strictly decreases it. Tensor coordinates and finite extensions therefore have primitive recursive list bounds. The only local classification inputs were isolated involutions from III and the subgroup recognition in 07-tori.
