# A transfer lemma for an unramified prime dividing the order just once

Let $G$ be a finite group, $n=|G|$, and let $p$ be odd with $p\mid n$ and $p^2\nmid n$. Let $m=n/p$. Suppose a splitting field for the ordinary representations is $K=\mathbf Q(\zeta_M)$ with $m\mid M$, $p\nmid M$. More precisely, all ordinary irreducibles should have matrix realizations over $K$. There is a sufficient test for this below. Fix a prime over $p$ and reduce stable lattices. The simple modular characters are indexed over the residue field, which contains the $m$-th roots.

**Theorem DL.** Each ordinary irreducible of degree divisible by $p$ reduces to a separate simple. On removing those rows and their simple modules, the decomposition matrix is the unsigned vertex-edge incidence matrix of a forest. Its vertices are the remaining ordinary irreducibles. Its edges are the remaining modular simples. Multiplicities are one at the two ends of an edge and zero elsewhere. Adjacent ordinary degrees have sum divisible by $p$. The number of trees is the number of conjugacy classes of elements with order divisible by $p$.

If every element of $G$ is conjugate to its inverse, each tree is a path. In particular if there is one such singular class, the remaining ordinary characters can be put in a line starting at the principal character. Restrict them to the elements of order prime to $p$. An endpoint gives the simple character of its one incident edge. Every internal vertex gives the sum of the two neighboring edge characters.

**Sufficient input.** It suffices that a Sylow group $P$ of order $p$ be its own centralizer and that $N_G(P)$ induce all automorphisms on $P$. Then one can take $M=m$, and there is exactly one singular class. The inverse-conjugacy condition for the path conclusion is still required.

This version is for applications such as [the seven-dimensional module](JankoModule.md). The proof does not assume a Brauer tree theorem. Its finite inputs are ordinary induction and elementary matrices from [Part I, Chapter 3](../../OddOrder/03-characters.tex), and the arithmetic of flags, residue primes and lattice bases in [Fields, FM-02 through FM-06](../../Transfer/Fields.md). In particular the hypothesis on **matrix realizations** is material.

## 1. Verifying the sufficient input and the prime

For the sufficient input, a singular element centralizes its order-$p$ power, hence belongs to the same order-$p$ group. Sylow conjugacy and the full automizer give just one singular class. Every elementary subgroup with order divisible by $p$ equals a conjugate of $P$, because in such a direct product the $p$-part has order $p$ and centralizes the other factors. Other elementary subgroups have exponent dividing $m$. By [Part I, integral induction](../../OddOrder/03-characters.tex#L1359) and the linear inducing sources there, an ordinary irreducible is a signed sum of characters induced from linear characters of subgroups of these elementary groups.

All the summands have $K$-models for $M=m$. The only question is a nonprincipal linear source on $P$. First induce to $N=N_G(P)$. The resulting character equals the augmentation character of the permutation representation on $N/B$ for a complement $B$ of order $p-1$. Indeed its values on $P$ are $p-1$ at the identity and $-1$ elsewhere by the full automizer, and its values outside $P$ are zero. In the affine action of $N$ every member outside $P$ has one fixed point. This gives a rational model which can be induced further. Now a difference of two actual $K$-modules with character an ordinary irreducible gives a $K$-model of it. The injection of the subtracted module into the first over a larger splitting field descends by the intertwiner minor on the integer grid, followed by averaging a projection, as in [Part I](../../OddOrder/03-characters.tex#L1544).

For general $M$ as in the theorem, use the ring of integers localized at the chosen prime, denoted by $R$, and write $k$ for its residue field. We require
$$
                               pR=\mathfrak m_R .                \tag{1}
$$
Here is the verification using FM-04. In the power order $A=\mathbf Z[\zeta_M]$ the trace determinant for its power basis is prime to $p$. The minimum polynomial divides $X^M-1$ integrally, so it remains square-free modulo $p$. The trace pairing of $A/pA$ is nonsingular. Indeed it splits as the pairing on a product of fields after factoring that polynomial, and after a finite splitting extension it is the ordinary dot product on the distinct root coordinates. The trace determinant is the reduction of the power-basis trace determinant because multiplication matrices reduce entrywise. If the determinant over the integers is $D$, all algebraic integers of $K$ lie in $D^{-1}A$ by the trace and adjugate argument. Localizing at $p$ thus gives the same arithmetic for $A$ as for the full ring of integers. The local factor modulo $p$ is a field. This proves (1). The $m$-th roots remain distinct over $k$ by the same separability argument.

## 2. A trace pairing on all the matrix entries

Choose a stable full free $R$-lattice for each ordinary irreducible, for example using a least-valuation maximal minor of the orbits of a basis as in FM-05. Write $d_i$ for the degree of the $i$-th irreducible. In the resulting matrix coordinates put
$$
       \Lambda=\prod_i M_{d_i}(R),\qquad
                   L=\operatorname{image}(RG)\ \subseteq\Lambda .
$$
Over $K$ these are full coordinates for the group algebra. This follows from simultaneous matrix action on simple modules and the degree-square sum. The coefficient of the identity in a product is the pairing
$$
             B(x,y)=\sum_i \frac{d_i}{n}\operatorname{Tr}(x_i y_i)
$$
by the trace in the regular representation. The dual $L^*$ for this pairing with values in $R$ equals $L$, since in the group basis every element pairs with its inverse. For the larger lattice the dual is obtained by multiplying each factor by $n/d_i$, using the matrix units. By ordinary degree divisibility and (1), this is the full factor at $p\mid d_i$, and $p$ times the full factor otherwise.

Thus $\Lambda^*\subseteq L$. In the factors $p\mid d_i$ all matrix units are already independent members of $L$, proving the assertion about the separate simples. Delete these direct factors and continue writing $L,\Lambda,B$ on the remaining factors. Then $L=L^*$ still holds and
$$
                p\Lambda\subseteq L\subseteq\Lambda.
$$
Let $B_0$ be the reduction of $pB$ on $\Lambda/p\Lambda$. It is nondegenerate since $p d_i/n$ is a unit in every factor still present. The image $A_0=L/p\Lambda$ is its own orthogonal complement. Indeed a lift $x\in\Lambda$ is orthogonal modulo $p$ to the image precisely when $B(x,L)\subseteq R$, by (1), hence when $x\in L$. We have obtained
$$
                    \dim_k A_0=\frac12\sum_i d_i^2 .            \tag{2}
$$
In particular the algebra $A_0$ here is the simultaneous image **in the chosen modular lattices**, possibly smaller than the entire corresponding part of the modular group algebra.

## 3. Equality in a triangular dimension bound

Write $S_j$ for the distinct remaining modular simples, $b_j$ for their dimensions and $m_{ij}$ for the multiplicities in the reductions just chosen. The facts needed from FM-02, FM-03 and FM-06 are as follows.

* All simples are absolutely simple over $k$, since it contains the required prime-to-$p$ roots, and the simultaneous action of $kG$ on their list is the full product of matrix algebras.
* On elements of order prime to $p$, an ordinary character restricts to the sum of the lifted simple characters with these multiplicities. The matrix of multiplicities has full column rank, and the number of all simples is the number of regular classes.

For the second assertion the lifted traces are obtained by lifting prime-to-$p$ eigenvalues with multiplicity. The restrictions of the ordinary basis span all functions on regular classes, giving one inequality on ranks. In the residue field the simple traces are independent by simultaneous action, since the traces take the same value at an element as at its prime-to-$p$ part. This gives the other inequality. The proof only needs the specified ordinary realizations and distinct lifts of the $m$-th roots, so the larger cyclotomic field used in the general statement of FM-06 can be omitted here.

The image $A_0$ contains an element acting on $S_j$ as a rank-one matrix unit of trace one and on every other remaining simple as zero. Pair it with the identity in $B_0$. The orthogonality of §2 gives
$$
                         \sum_i d_i m_{ij}\equiv0\bmod p.        \tag{3}
$$
No column is zero by full rank, and none can have sum one since $p\nmid d_i$. Thus $m_j=\sum_i m_{ij}\ge2$.

Now choose composition flags and use the same model for every occurrence of a given simple. The matrix of a group algebra element is upper block triangular on each flag. Its diagonal blocks are identical at all occurrences of the same simple. Consequently
$$
 \begin{aligned}
       \dim_k A_0
       &\le\sum_j b_j^2+
                \tfrac12\sum_i\left(d_i^2-\sum_j m_{ij} b_j^2\right)\\
       &=\tfrac12\sum_i d_i^2-\tfrac12\sum_j (m_j-2)b_j^2 .
 \end{aligned}                                                    \tag{4}
$$
Comparison with (2) forces $m_j=2$ for every column, and equality in the matrix-space inclusion itself. The two occurrences are in distinct rows by (3) since $p$ is odd. Every column is therefore an edge with ends of opposite degree residue. Parallel edges are impossible by full column rank.

Every vertex meets an edge by positive dimension of its lattice reduction. Every connected component is bipartite since the successive residues alternate between $d$ and $-d$ modulo $p$. Its columns are independent and lie in the kernel of the linear form summing one part minus the other. The number of edges is at most the number of vertices minus one and connectivity gives equality. Thus it is a tree. The global difference of vertex and edge counts is the difference between all ordinary and modular list lengths, which counts the singular classes.

## 4. Duality forces a line

Suppose now that every element is conjugate to its inverse. The ordinary modules are selfdual by their characters, over $K$ by the intertwiner argument. Every simple over $k$ is selfdual since its trace equals its dual trace and the simultaneous action separates simples.

Fix a remaining ordinary module with chosen lattice $T$. Its reduction has distinct simple factors $S_1,\ldots,S_b$ in order along a composition flag from the bottom. It has **only** the invariant subspaces of this flag. Indeed equality in (4) gives the whole upper block triangular algebra on this row, as there is no repeated label within the row. For an invariant subspace take the highest block with any nonzero component in it. The full diagonal action and all maps from this block into earlier ones give the entire corresponding prefix of the flag.

Let $T'$ be any other stable full lattice on the same ordinary module. Scale it by a power of $p$ to lie in $T$ but not in $pT$, possible by (1) and finite basis valuations. The projection of $L$ to this row contains $pM_{d_i}(R)$, so applying these matrices to a member of $T'$ with a unit coordinate gives $pT\subseteq T'$. The image $T'/pT$ is therefore a prefix of the flag, say through $S_a$. The reduction $T'/pT'$ admits a composition flag in the order
$$
                      S_{a+1},\ldots,S_b,S_1,\ldots,S_a .
$$
Indeed its submodule $pT/pT'$ is isomorphic to $T/T'$ by multiplication by $p$, and the quotient is $T'/pT$.

Take for $T'$ the transported dual lattice. Its reduction is the dual of the reduction of $T$, unchanged up to isomorphism by the scaling, so it also has just one composition flag. By annihilators and selfduality of the simple factors its order is the reverse $S_b,\ldots,S_1$. This must be a cyclic shift of the first order. For distinct labels this forces $b\le2$, since at $b\ge3$ the two cyclic neighbors of $S_1$ are distinct. Every tree is therefore a path. The principal character reduces to one simple, so it is an endpoint. This proves DL.

## 5. Bounds and applicability

One can carry out these arguments in the finite local arithmetic of FM-04. In particular the proof uses no completion, infinite lift of an idempotent, or list of all lattices. In §1 the induced sources and their coefficients have the bounds of [Part I, Chapter 3](../../OddOrder/03-characters.tex#L1563). Replacement of an induced source on $P$ preserves its final dimension. The grid minor and averaging use these same bounds. The power order has rank at most $M$. Its integral-coefficient trace matrices, their reductions and the local membership comparisons are covered by FM-04 with the power basis. The stable basis search on a $d$-dimensional row uses at most $(nd)^d$ trials. The spaces in §§2–3 have total matrix dimension at most $n$, flags at most $n$ steps and group-basis tests at most $n$ entries before linear combinations. One can compute the orthogonal complement in (2) by elimination over the finite residue field, or use the displayed duality argument on lifts of one basis. In §4 only the original lattice and its dual under one computed nonsingular intertwiner are needed. Scaling is bounded by the valuations of finitely many basis coordinates. The graph and ordering tests have at most $n$ vertices and columns. These are primitive recursive bounds with the supplied group and field parameter, subject exactly to the realization hypothesis stated at the start or its sufficient test.
