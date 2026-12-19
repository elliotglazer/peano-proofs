# Sections of large exponent in finite matrix groups

## 1. A torus bound for sections

Let $H\le\operatorname{GL}_D(K)$ over a finite field of
characteristic $r$. Suppose its elements of order prime
to $r$ are conjugate over finite field extensions into
a diagonal torus with at most $m^s$ elements killed by
$m$ for each $m$ prime to $r$. Conjugacy here need only
be conjugacy by matrices, with one common torus. Then
$$
  C_m^h\text{ a section of }H,\quad (m,r)=1
          \quad\Longrightarrow\quad m^h\le (D!)^2 m^s .       \tag{1}
$$
No assumption is made that the given abelian section
is realized by a subgroup.

Take a subgroup $P$ minimal among the subgroups of the
upper term in the section mapping onto $C_m^h$, and write
$R$ for its kernel. For each Sylow subgroup $T$ of $P$,
$TR$ is normal in $P$ since its image is normal in
$P/R$. By Sylow conjugacy in $TR$ we have
$P=R N_P(T)$, so minimality gives $P=N_P(T)$. Thus
$P$ is nilpotent, and no prime outside the divisors of
$m$ occurs, by deletion of an unused direct factor.

Over a splitting extension $P$ has an abelian subgroup
$A$ of index at most $D!$. To recall the short proof,
an irreducible representation of a finite nilpotent
group in coprime characteristic is monomial. Pass
first to the faithful image. If it is nonabelian,
choose an element in the second center outside the
center. It generates with the center a noncentral
abelian normal subgroup. Its weight spaces are
transitively permuted and there is more than one,
by faithfulness. The stabilizer acts irreducibly on a
chosen weight space, since a proper invariant subspace
would propagate to one in the original module. Induct
there, then transport the resulting basis to the other
spaces. The abelian case uses a single line. Maschke
decomposition now gives a monomial basis for the full
representation, so take the kernel on its $D$ positions.
An extension containing the roots of unity of order
$|P|$ suffices for all the abelian weight decompositions.

The image of $A$ in the given section has order at most
$|A/A^m|=|A[m]|$ since it has exponent dividing $m$.
In a fixed simultaneous diagonalization each matrix of
$A[m]$ is specified by the ordered list of its eigenvalues.
Every such list is a permutation of the list supplied
by an element of the given torus killed by $m$. Thus
$|A[m]|\le D!m^s$, proving (1).

For every indexed exceptional or half group use its
actual covering matrices in dimension $D\le248$.
Its sections lift to sections of that matrix group.
We can take $s\le8$, by the torus conjugacy calculation
of [OddGeometry §1](../outer/OddGeometry.md). In detail
the split torus in the geometric group is given by
independent simple-coroot parameters. An element of
finite order prime to the matrix characteristic is
conjugate into a Borel subgroup by the closed saturation
and density argument there, then into the torus in the
finite triangular group by coprime complement conjugacy.
The conjugacy proof in that section uses no restriction
to odd characteristic.

## 2. A test for defining characteristic

Suppose $\operatorname{PSL}_2(q)$, $q=p^f$ odd, is
a section of a matrix group of degree $D$ in
characteristic other than $p$. Then
$$
                    q\le\max(D^{2D},\,2D!+1).                \tag{2}
$$
In fact the upper unipotent group in the section has
rank $f$, so $f\le2D$ by
[LargeAlternating §2](LargeAlternating.md). If $p\le D$
this suffices. Otherwise take the upper triangular
projective group in that section and its preimage $L$
in the matrix group. A Sylow $p$-subgroup $P$ of $L$
projects onto the upper unipotent group. Its normalizer
in $L$ maps onto the projective triangular group, since
the latter has a normal Sylow $p$-subgroup and Sylow
conjugacy applies in its preimage. But $P$ is abelian
by the monomial argument of §1 since $p>D$. The action
of its normalizer on $P$ is detected on the at most $D$
distinct weight characters of $P$ in the natural module,
by faithfulness. Its order is therefore at most $D!$.
On the upper unipotent image this action gives all
multiplications by squares of field units, of order
$(q-1)/2$. This proves (2).

Both estimates use only finite lists. In (1) the
eigenvalues needed for the count are $m$-th roots of
unity in one splitting field, regardless of the field
extensions used in the conjugacies. The group and
weight-space arguments use the bounds of I.2–3, with
strictly decreasing dimension in the nonabelian step.
The geometric input to the exceptional application is
exactly the split matrix argument cited above.
