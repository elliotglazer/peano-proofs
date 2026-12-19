# The prime-three normalizer calculation over the prime field

This gives an alternative proof of
[the B2 normalizer lemma](../B2/odd-normalizer.md) at three.
The new step uses five linear operators on matrices over
\(\mathbb F_3\), in the style of [Normalizer §1](Normalizer.md).
The argument applies in particular to every solvable group of odd
order used in [LocalFusion](LocalFusion.md). All dimensions below
are finite.

## 1. Quadratic action at three

**Lemma.** Let \(x=1+N\in\operatorname{GL}(V)\), \(N^2=0\),
over \(\mathbb F_3\). If \(x\) normalizes an \(r\)-group
\(L\le\operatorname{GL}(V)\), with \(r\ne3\) prime, and either
\(r\) is odd or \(L\) is abelian, then \(x\) centralizes \(L\).

Write \(y^x=x^{-1}yx,\ [y,g]=y^{-1}y^g\). Suppose first that
\(L\) is abelian. For \(y\in L\), both \(y^x,y^{x^{-1}}\)
commute with \(y\). Subtracting the expansions of these two
conjugates gives \(2(yN-Ny)\), so \(y^2N-2yNy+Ny^2=0\).
Equivalently the operator \(T(a)=y^{-1}ay\) on matrices has
\((T-1)^2N=0\). Since \(T^m=1\) for \(m=|y|\) prime to three,
iteration gives \(0=m(T-1)N\). This proves the abelian case,
including \(r=2\).

Now \(r\ge5\). Suppose there is a counterexample and replace
\(L\) by a smallest \(x\)-invariant subgroup on which \(x\)
acts nontrivially. It is nonabelian. The proper characteristic
subgroups \(Z=Z(L)\) and \(L'\) are fixed pointwise. The latter
is proper since a nontrivial finite \(r\)-group has a quotient of
order \(r\). The differences \(t^{-1}t^x\) generate \(L\).
Otherwise they all lie in a proper \(x\)-invariant subgroup,
so each is fixed by \(x\) and has cube 1 since \(x^3=1\),
forcing it to be trivial. The two elements \(t,t^x\) induce
the same conjugation on \(L'\) because \(x\) fixes \(L'\)
pointwise. Thus the differences centralize \(L'\), and
\(L'\le Z\).

Choose a difference \(y=t^{-1}t^x\notin Z\), and write
\(y_i=y^{x^i}\), with subscripts modulo three. In \(L\) we have
\[
                     y_0y_1y_2=1                                      \tag{1}
\]
by telescoping. In the matrix algebra we have
\[
           y_0+y_1+y_2
          =y+(1-N)y(1+N)+(1+N)y(1-N)=NyN .
\]
Here \(-2=1\) in the field. Hence
\[
                  \sum_{i,j=0}^2 y_i y_j=(NyN)^2=0.                 \tag{2}
\]

Define homomorphisms \(\chi_i:L\to Z\) by
\(\chi_i(g)=[y_i,g]\), using class two. Their images are equal to
one group \(D\) since \(x\) fixes \(Z\) pointwise. Likewise the
three ratios \(\chi_{i+1}\chi_i^{-1}\) have one common image
\(B\le D\), by cyclic shifts. We have \(B\ne1\), since otherwise
the three homomorphisms agree and (1) gives \(\chi_0^3=1\).
As \(r\ne3\), this would say \(y\in Z\).

For every unordered pair \((i,j)\ne(0,0)\) with \(0\le i\le j\le2\),
the image of
\[
                       \chi_i\chi_j\chi_0^{-2}                     \tag{3}
\]
contains \(B\). The five checks are as follows.

| Pair | Homomorphism in (3) | Image |
| --- | --- | --- |
| \(0,1\) | \(\chi_1\chi_0^{-1}\) | \(B\) |
| \(0,2\) | \((\chi_0\chi_2^{-1})^{-1}\) | \(B\) |
| \(1,1\) | \((\chi_1\chi_0^{-1})^2\) | \(B\) |
| \(2,2\) | \((\chi_0\chi_2^{-1})^{-2}\) | \(B\) |
| \(1,2\) | \(\chi_0^{-3}\) by (1) | \(D\) |

The squares and cubes are bijective on the abelian \(r\)-groups
in the table. Fix \(1\ne z\in B\). For each of the five pairs
choose \(g=g_{ij}\in L\) mapping to \(z\) in (3). Apply
successively to (2) the five linear operators
\[
           P_{ij}(a)=g^{-1}ag-a\,\chi_i(g)\chi_j(g).
\]
On \(y_k y_l\) multiplied on the right by a linear combination of
matrices of \(Z\), this amounts to right multiplication by
\(\chi_k(g)\chi_l(g)-\chi_i(g)\chi_j(g)\).
Indeed the central matrices commute with every member of \(L\).
The operator therefore kills both orders of the indicated pair.
On \(y_0^2\) the multiplier is \(\chi_0(g)^2(1-z)\). The only
surviving term of (2) yields
\[
            y_0^2\left(\prod_{(i,j)}\chi_0(g_{ij})^2\right)
                                  (1-z)^5=0 .
\]
The first two factors are invertible. Consequently
\((1-z)^9=0\), so \(z^9=1\) in characteristic three. This
contradicts its nonidentity \(r\)-power order and proves the
lemma. \(\square\)

The oddness restriction has a specific role in the two squared
ratios. For a quaternion group the images of these squares can
be trivial. [check_b4.py](check_b4.py) contains an explicit
quadratic counterexample for a nonabelian 2-group.

## 2. Application to the normalizer formula

Let \(H\) be finite solvable with abelian Sylow 2-subgroups and
\(1\ne P\in\operatorname{Syl}_3(H)\). Define \(D(P)\) as the
intersection of the abelian subgroups of maximum order in \(P\).
Then
\[
                    H=O_{3'}(H)N_H(D(P)).
\]

Use [Normalizer §§2–4](Normalizer.md) at \(q=3\). In §2 every
group used in the linear stability argument is an image of a
subgroup of \(H\). In each such group, the Sylow 2-subgroups
remain abelian by Sylow containment and surjectivity onto Sylow
subgroups in quotients. Therefore every normal \(r\)-subgroup
with \(r\ne3\) in the linear argument satisfies the lemma.
After this step the proof of stability uses only solvability,
a 3-group kernel and the Frattini quotient. Replacement in §3
uses oddness, and the remaining normality and lifting proof
of §4 is unchanged.

This supplies one route to the exact input used by
[LocalFusion](LocalFusion.md) at three, independently of the
choice of splitting fields, representations of matrix algebras
and estimates of ranks in the alternative B2 proof. The same
formula for primes at least five remains [Normalizer](Normalizer.md).

## 3. Arithmetic and finite checks

For \(d=\dim V\) the matrix algebra has \(3^{d^2}\) elements.
The extremum can use subgroup masks of \(L\), the choices
\(t,z,g_{ij}\) range over \(L\), and there are five applications
of operators on the nine terms of (2). The proof therefore has
the finite-table interpretation in \(I\Sigma_1\) of
[Normalizer §5](Normalizer.md). No induction on a varying field
or on an ambient class of groups occurs.

Run `node check-three.mjs` to reproduce the [finite checks](three-results.txt).
For \(r=5,7,11,13,17,19,23\), the script uses the group
\(\mathbb F_r^2\times\mathbb F_r\) with product
\((v,t)(w,s)=(v+w,t+s+\det(v,w))\). Let \(x\) act on the
plane by the matrix with rows \((0,-1),(1,-1)\), fixing the
center. For every noncentral difference \(y\) and every
\(z\in Z^\#\), it applies the five operators to the expansion of
the square in (2) in the group algebra over \(\mathbb F_3\).
The 26,304 outputs all equal the predicted nonzero term. This
checks the projection argument. In these examples the action
matrix on the regular representation has order three and is
**not quadratic**, so the square being projected is nonzero.
