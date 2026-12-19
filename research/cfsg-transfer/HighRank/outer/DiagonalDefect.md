# A diagonal detects the full odd obstruction

## 1. Statement

Let $X$ be finite, $U=O(X)$ its odd core, and $t$ an involutory automorphism of $X$. Suppose $t$ interchanges two distinct components $L_1,L_2$ of $X/U$. Let $K_i$ be the canonical lift of $L_i$ in $X$. The component
$$
                    M=\{x x^t:x\in L_1\}
$$
of the fixed group in the quotient corresponds to a canonical lift $J$ in $C_X(t)$ by [LocalTransfer §§1–3](LocalTransfer.md). In particular $J/O(J)\simeq M$ and $J$ projects onto $M$. The central quotient $L_1\to M$ may have a nontrivial kernel.

Assume $L_1$ has $2$-rank at least two. We prove
$$
 \begin{split}
       A&=K_1K_2,\qquad B=[A,U],\qquad I=[J,C_U(t)],\\
       B&=\langle I^a:a\in A\rangle .                            \tag{1}
 \end{split}
$$
In particular if $J$ is an actual quasisimple component then **both $K_i$ are actual quasisimple components**. There is no requirement of a maximum. The rank condition concerns $L_1$, and equivalently $L_2$, before the map onto $M$.

More precisely if the equality in (1) fails there is an odd prime $p$ dividing the index of its right side in $B$ and a nontrivial absolutely irreducible representation
$$
                          L_1\longrightarrow\mathrm{SL}_2(k)    \tag{2}
$$
over a finite field of characteristic $p$. The obstruction on an elementary quotient has the tensor form described in §3.

## 2. Reduction to a diagonal action

Use the elementary component and displacement rules of [LocalTransfer](LocalTransfer.md). The lifts normalize one another and are normalized by $U$. Since the product $A$ surjects onto $L_1 L_2$, we have $J\le A U$ and $J\le A$ by perfectness. Also
$$
        B=[K_1,U][K_2,U]\le A\cap U,\qquad [A,B]=B .
$$
For the last equality use $[K_i,[K_i,U]]=[K_i,U]$. The images of the $K_i$ in $A/B$ commute. Indeed $[K_1,K_2]\le O(K_1)\cap O(K_2)$, and each $O(K_i)$ has central image in $K_i/[K_i,U]$. Thus the commutators vanish there by the central displacement argument for the perfect groups. Equivalently, each $K_i$ acts trivially on the other modulo its odd core, hence trivially modulo its odd obstruction.

Let $B_0=\langle I^a:a\in A\rangle$. It is invariant under $A,t$ and is contained in $B$. If $B_0<B$, choose a maximal proper subgroup of $B$ above $B_0$ invariant under $A,t$. Such subgroups are normal in $B$ since $B\le A$. The quotient $V$ by the chosen subgroup is nontrivial elementary abelian of some odd characteristic $p$ by solvability. The actions satisfy
$$
           [V,A]=V,\qquad [C_V(t),J]=1 .                         \tag{3}
$$
The second assertion follows by lifting fixed vectors to $C_B(t)\le C_U(t)$, whose commutators with $J$ were removed.

For clarity the action on $V$ of $J$ is precisely the diagonal in the two commuting actions of the $K_i$. Let $A_i$ denote the image of $K_i$ on $V$. Since $B$ acts trivially there, each $A_i$ is a quotient of $K_i/[K_i,U]$, and the image of $O(K_i)$ is central. The $A_i$ commute, are perfect and are interchanged by $t$. In the product $A_1 A_2$ the map to
$$
                     A_1/Z(A_1)\times A_2/Z(A_2)
$$
has central kernel. Each nontrivial $A_i$ is quasisimple, as it is a nontrivial perfect quotient of a central extension of $L_i$. Its simple quotient is the one of $L_i$. Both are nontrivial by (3) and interchange.

The action image of $J$ in this simple product is the full diagonal under the $t$-identification, since its projection to $X/U$ is $M$. This can also be checked on a word $k_1 k_2\in J$. The simple projection of $k_i$ in $L_i/Z(L_i)$ is its projection in $A_i/Z(A_i)$ under the preceding identification. Indeed the map $K_i\to A_i/Z(A_i)$ kills $O(K_i)$ and has exactly the center as its kernel on $L_i$. The image of $J$ is perfect and so equals the perfect diagonal
$$
                          \{a a^t:a\in A_1\}
$$
in $A_1 A_2$, as both surject onto the same group modulo a central kernel. Thus we may use the external direct product $A_1\times A_1$, with the second copy acting via $t$, and $t$ interchanging the copies. Its diagonal centralizes $C_V(t)$.

## 3. The two possible signs

Extend scalars to a finite field $k$ as in [Part I, Chapter 3, simultaneous splitting](../../OddOrder/03-characters.tex), for the action on $V$ of the semidirect product $(A_1\times A_1)\rtimes\langle t\rangle$ and its restrictions to each of the two factors. Take an absolutely simple quotient $W$ of the extended module for the full semidirect product. The commutator and fixed-space conditions (3) persist. Indeed the fixed space descends to every quotient by averaging over $\langle t\rangle$, and the direct product has full commutator on every quotient. This works also if $p$ divides the acting group order.

Choose a simple submodule $S$ for the direct product in $W$. Then $W=S+tS$. If this is a direct sum, the diagonal acts trivially on $S$ by projection from the fixed vectors $v+tv$ for $v\in S$. It acts trivially on $tS$ as well. Since the diagonal normally generates the direct product of two copies of a perfect group, this contradicts (3). Indeed commutation with the first factor generates that factor, and likewise for the second.

Thus $W=S$ is simple for the direct product. Write $E$ for a simple submodule under the first copy. Its translates by the second copy span $W$ and are isomorphic as modules for the first. A maximal direct sum of such translates is all of $W$, since any further simple submodule meets the sum either trivially or in itself. The commuting endomorphisms of $E$ are the scalars by the simultaneous splitting, using that $E$ is a simple section of the restriction of the original module. Hence evaluation gives an isomorphism
$$
           E\otimes_k \operatorname{Hom}_{A_1}(E,W)
                       \longrightarrow W .
$$
The second space is simple for the second copy, since a proper nonzero invariant subspace would give one in $W$. Conjugation by $t$ identifies the two simple module types. Choose an isomorphism to obtain $W=E\otimes E$ with the copies acting on the indicated factors and diagonal acting by $a\otimes a$.

The flip $\tau$ of the tensor factors and $t$ induce the same interchange on the direct product. Hence $t=\tau$ or $t=-\tau$, by scalar commutant and $t^2=1$.

* For $t=\tau$ each $u\otimes u$ is fixed, so the diagonal preserves it pointwise. Each group element preserves every line in $E$, hence acts by a scalar, giving trivial action by perfectness.
* For $t=-\tau$ the whole exterior square is fixed and the diagonal acts trivially there. If $\dim E\ge3$, every two-space is preserved since a nonzero decomposable exterior tensor determines its two-space by exterior multiplication. Intersecting two-spaces gives all the lines, again impossible. Dimension one gives only a trivial action by perfectness. Thus $\dim E=2$ and the determinant is one.

This proves the asserted two-dimensional obstruction on $A_1$. The composite from $K_1$ kills $O(K_1)$, since this odd group acts by central scalars on the absolutely simple $E$ and a scalar of determinant one has order at most two. Hence it factors as (2). The rank-two exclusion is exactly [ThirdLayer §4](ThirdLayer.md). This proves (1).

If $J$ is an actual component, it centralizes the normal odd subgroup $C_U(t)$ of $C_X(t)$. Thus $I=1$, and (1) gives $[K_i,U]=1$, as claimed. Conversely these two equalities put $J$ in a product of actual components and give $[J,C_U(t)]=1$. For the latter direction alone no rank hypothesis is needed.

## 4. A sharp distinction between the two ranks

Take $L=\mathrm{SL}_2(5)$ on $E=\mathbf F_5^2$ and form
$$
     A=(L\times L)/\langle(-I,-I)\rangle,\qquad
     X=(E\otimes E)\rtimes A .
$$
Use the ordinary two-factor action and let $t$ swap the two copies on $A$ and act by the negative flip on the tensor space. The scalar pair removed acts trivially, so the construction is well defined. The group $L$ is perfect and quasisimple with quotient $\mathrm{PSL}_2(5)$ by the elementary rank-one calculations of Part III. Its sole involution is $-I$.

Here $U=O(X)=E\otimes E$ since $A$ has trivial odd core by projection to the two simple quotients with central $2$-kernel. Each supporting lift contains the full $U$, since the central sign of that factor inverts $U$ and hence $[U,L_i]=U$. Both are defective. But $C_U(t)$ is the exterior square and the diagonal acts trivially by determinant one. In $A$ the fixed elements are represented by $(x,x)$ and $(x,-x)$. Thus the diagonal $M\simeq\mathrm{PSL}_2(5)$ is an actual component of $C_X(t)$, since it is perfect and normal there. Its rank is at least two, whereas each supporting $L_i$ has rank one. One may see a four in the quotient from the matrices
$$
            \begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
            \begin{pmatrix}2&0\\0&-2\end{pmatrix}
$$
which square to $-I$ and anticommute. This example shows why rank solely on the diagonal component is insufficient.

If selection is by maximum simple quotient order and then maximum **quasisimple component order** at that simple quotient, a diagonal of the selected order makes $L_1\to M$ injective by the size comparison. In that particular use the two rank conditions agree.

## 5. Finite bounds

For input group order $n$, the operators on $V$ come from groups of order at most $2n^2$, and the elementary dimension is at most $n$. The simultaneous splitting uses at most three modules of that dimension, so extension degree at most $\max(2,n)^{3n}$ suffices. The tensor, fixed-space and evaluation arguments are identities on finite matrices, requiring no assumption that the full modular representation is semisimple. Choice of a quotient above $B_0$ uses only the finite subgroup masks. Together with LocalTransfer, the linear-algebra and rank-one inputs indicated above give the stated bounded mathematical argument.
