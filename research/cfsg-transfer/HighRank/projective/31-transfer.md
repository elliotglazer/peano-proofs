# A shorter transfer proof for the diagonal cases

## 1. The order of a local Sylow subgroup can be retained

Let \(T\) be a Sylow two-subgroup of a perfect finite group \(G\), and \(t\) an involution. Call a conjugate \(a\in T\) of \(t\) full if
\[
                            |C_T(a)|=|C_G(t)|_2 .
\]
For every homomorphism \(\lambda:T\to\mathbb F_2\),
\[
         \sum_{[a]_T\ \mathrm{full},\,a\sim_G t}\lambda(a)=0 .     \tag{1}
\]
The number of summands is odd. In particular every index-two subgroup of \(T\) contains a **full** conjugate of \(t\).

Indeed transfer at \(t\) into the abelian target is zero by perfectness. The cycles of length two give zero individually. For fixed cosets with \(t^g\) in the \(T\)-class of \(a\), the number of choices of \(g\) is \(|C_G(t)|[T:C_T(a)]\), by counting the transporters to each class member. Dividing by \(|T|\) gives
\[
                            |C_G(t)|/|C_T(a)|
\]
cosets. This integer is odd exactly for a full class. Since the total number of cosets is odd, so is the number of full classes. This proves (1), and taking the homomorphism with the prescribed kernel gives the last assertion. The same conclusion for the subgroup \(T\) itself follows by Sylow conjugacy at \(t\).

For an application, let \(V\) be any elementary abelian four normal in \(T\). As \(|{\rm GL}_2(2)|=6\), \(C_T(V)\) has index at most two. Thus we may choose a conjugate \(a\in C_T(V)\) of \(t\) with \(V\triangleleft C_T(a)\) and \(C_T(a)\) a full Sylow subgroup of \(C_G(a)\). Moreover if \(|T|>2|C_G(t)|_2\), no member of \(V\) can be conjugate to \(t\), by its centralizer size. The normal-four existence argument of [22 §2](22-dihedral.md) applies whenever \(T\) contains an elementary abelian eight.

This elementary count is useful in the dihedral involution-centralizer problem, where full centralization is prominent in [Lynd, *A characterization of the 2-fusion system of* \(L_4(q)\), Theorem A](https://arxiv.org/abs/1303.5998). No fusion-system hypothesis or theorem is used for (1).

## 2. A direct order bound

Suppose a Sylow two-subgroup of \(C_G(t)\) is isomorphic to
\[
          \langle t\rangle\times D,\qquad
          D=\langle r,s\rangle\ \text{dihedral},\qquad |r|\ge8 .
\]
Then
\[
                              |T|\le2|C_G(t)|_2 .                  \tag{2}
\]
In fact choose \(V,a\) as in §1. In \(C_T(a)\) the subgroup \(V\) has image in the dihedral group consisting of the identity and possibly its central involution. A reflection in the image would yield at least four reflections there by rotation conjugacy, in addition to the identity. The only involution in the rotations is the half-turn. Hence \(V\) is exactly the center of \(C_T(a)\), so contains \(a\), giving (2). This argument fails for the dihedral group of order eight, which has normal fours.

In the odd outer case of [22](22-dihedral.md), when the rotation order \(m\ge8\), the normal four therefore contains a conjugate of \(t\) and §2 of that note finishes the proof. For \(m=4\) the original argument remains applicable. In the split determinant case of [29](29-diagonal.md), the rotation order is \(n\ge8\). Its §2 already proves \(|T|>2|S|\) for \(S\) Sylow in \(C_G(t)\), contrary to (2). Thus [30](30-four.md) is an independent longer argument at that point. More directly, once \(Q=T\) is known from (2), the odd-shift branch of 29 uses the same transfer as 22 §2 without the second-center computation. In the even-shift branch the four \(K\) would have to lie in \(Q'\), although neither possible \(Q'\) has a four of that involution type. This completes the diagonal cases.

The proof uses only the transfer formula of [Part I, Chapter 2](../../OddOrder/02-solvable.tex) and bounded transporter and conjugacy scans. In particular the full conjugate may depend on the homomorphism, and an arbitrary commuting conjugate need not be full.
