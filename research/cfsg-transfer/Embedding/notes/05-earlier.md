# Earlier argument for the binary flag module and the central layer

These are edited mathematical extracts from the earlier 05-frobenius.tex
at SHA256 **39469A7CE8931CD8B87BB92C8E9D9125CF3A168880757821CF5261B0BF91AC67**.
The notation is expanded for reading independently. The extracts preserve
the proofs replaced in e05:modules(i) and e05:layers and the related
finite bounds. The proof of e05:modules(ii) by elementary matrices and
the subsequent lifting argument are unchanged in the chapter. This
record is supplementary and introduces no dependence of the chapter on
this note.

## The simple flag kernel via two opposite flags

The earlier first clause of e05:modules asserted that every simple
binary module of dimension at most six for $J=\mathrm{GL}(V)$, with
$V=\mathbb F_2^3$, has dimension one or three.

Take a basis $e_1,e_2,e_3$. A point is a nonzero vector, a plane a
two-dimensional subspace, and a flag an incident pair $(v,T)$.
There are 21 flags. The stabilizer of
$f=(e_1,\langle e_1,e_2\rangle)$ is the upper unitriangular group
$D$ of order eight. Indeed $J$ has order $7\cdot6\cdot4=168$ and
is transitive on flags by extension of bases. The binary permutation
module $\mathcal F$ on the flags maps to the direct sum of the two
endpoint permutation modules by taking each flag to the sum of its
two endpoints. Its image consists of the vectors of even total
coordinate sum. The incidence graph is connected, so adding the
endpoint sums along paths gives all pairs of endpoints. Thus the
kernel $\mathcal R$ has dimension $21-(14-1)=8$.

A flag $(v,T)$ is opposite $f$ if $v\notin\langle e_1,e_2\rangle$
and $e_1\notin T$. There are four choices of $v$ and two of $T$ for
each. The sum $w_f$ of these eight flags is $D$-fixed and lies in
$\mathcal R$, since every endpoint belongs to zero or two of them.

We first prove $C_{\mathcal R}(D)=\langle w_f\rangle$. For a column
$v$ let $i$ be the last nonzero coordinate, and for the row defining
$T$ let $j$ be the first nonzero coordinate. These indices are
invariant under $D$, and incidence excludes $i=j$. The columns of
given $i$ form one orbit with representative $e_i$. Its stabilizer
induces the full upper unitriangular group on the two remaining
coordinates modulo $\langle e_i\rangle$, since the elementary addition
on those coordinates fixes $e_i$. The three incident plane rows are
therefore a singleton with the larger possible $j$ and a pair with
the smaller $j$. In a $D$-fixed element of $\mathcal R$ the two equal
coefficients on the pair cancel at the point, leaving zero on the
singleton. This eliminates

$$
                  (1,3),\quad(2,3),\quad(3,2).
$$

On the dual space with reversed basis the same upper unitriangular
group occurs. Interchanging points and planes replaces $(i,j)$ by
$(4-j,4-i)$. Thus the plane conditions eliminate $(1,3),(1,2),(2,1)$.
The remaining pair $(3,1)$ is precisely the opposite flags, one orbit
by the column and row calculations. This proves the fixed-space
assertion.

The translates of $w_f$ span $\mathcal R$. Put
$f'=(e_3,\langle e_2,e_3\rangle)$ and let $D'$ be its stabilizer.
Project onto the eight coordinates opposite $f'$, permuted
transitively by $D'$. The projection of $w_f$ has weight three.
A common opposite has point $e_1+c e_2+e_3$ and plane row $(1,b,1)$
with $bc=0$, giving three choices. The span of the projected
$D'$-translates has zero orthogonal complement for the coordinate
dot product. Otherwise that invariant subspace would have a nonzero
$D'$-fixed vector, since the nonzero vectors of a nonzero binary space
are odd in number and $D'$ is a $2$-group. Transitivity makes this
the all-ones vector, whose pairing with the projection is one.
Therefore the projected span has dimension eight, proving the spanning
claim. Any nonzero submodule of $\mathcal R$ contains a nonzero
$D$-fixed vector by the same orbit argument, hence contains $w_f$ and
is $\mathcal R$. This proves simplicity.

The point module maps onto $V$ by the point labels. Its kernel is the
sum of the constants and the evaluations of linear forms, of dimensions
one and three. Indeed all seven points sum to zero, as do the four
points where a nonzero form has value one, the latter set being a
coset of a binary plane. The evaluation map is injective, its image
misses the nonzero constant, and the kernel has dimension four. The
plane module has the dual description by its row labels. The natural
and dual modules are simple by transitivity on their nonzero vectors.
Thus the sum of the endpoint modules has an invariant filtration with
simple factors of dimensions one and three.

For a simple binary $J$-module $M$ of dimension at most six, take a
nonzero $D$-fixed vector by the orbit count. Sending each translate
of $f$ to the corresponding translate of this vector gives a
surjection $\mathcal F\to M$, since $D$ is the full stabilizer of
$f$. It kills the simple submodule $\mathcal R$ by dimensions.
Now $\mathcal F/\mathcal R$ embeds in the sum of the endpoint modules.
Intersect with the preceding filtration, so that each successive
factor embeds in a simple factor and is therefore zero or the whole
factor. The first term with nonzero image in $M$ gives a simple
factor mapping onto $M$. This proves the earlier assertion.

## Bounding the whole central layer before choosing a simple subspace

In the setting of e05:three let $C=C_B(V)$, a $2$-group, with
$J=B/C=\mathrm{GL}(V)$. Its involutions are the seven nonzero
vectors of $V$. An element $s$ of order seven in $B$ acts freely on
those seven vectors. A nontrivial fixed element of $C$ would have a
power which is a fixed involution. Thus $C_C(s)=1$. This remains true
on invariant quotients since fixed cosets of size a power of two
have a fixed representative under $s$.

Take $A$ normal in $B$, central in $C$, isomorphic to
$(\mathbb Z/2^m\mathbb Z)^3$ with $A[2]=V$, initially $A=V$.
When $A<C$, consider the nonzero binary module $T=Z(C/A)[2]$ and
the equivariant map

$$
       q:T\longrightarrow A/A^2,\qquad q(xA)=x^2A^2 .
$$

Centrality makes the map well defined. If $x^2\in A^2$, choose
$y\in A$ with $x^2=y^2$. Then $(xy^{-1})^2=1$, so $xy^{-1}\in V$
and $x\in A$. Thus $q$ has a unique zero.

The map $q$ is quadratic in binary coordinates. For lifts $x,y$
from $T$, the commutator $[y,x]$ lies in $A\le Z(C)$, so
$(xy)^2=x^2y^2[y,x]$. The commutator term is independent of the
lifts and multiplicative in each variable by centrality. Consequently
the cross term modulo $A^2$ is bilinear. Expanding on a basis gives
three coordinate polynomials $q_i$ of degree at most two. In
$\mathbb F_2$ the parity of the number of common zeros is

$$
                   \sum_{z\in T}\prod_{i=1}^3(1+q_i(z)).
$$

If $\dim T>6$, every monomial misses a variable, so summing over
that variable makes its contribution zero. This contradicts the
unique zero. Hence $\dim T\le6$.

Choose a minimal nonzero $J$-invariant subspace $M$ of $T$. Its
dimension is three by the earlier module result, since $s$ would
fix a binary line pointwise. Raising to the power $2^{m-1}$
identifies $A/A^2$ equivariantly with $V$. The restriction $q|_M$
thus gives an equivariant bijection $M\to V$, because its image
contains a nonzero vector and hence all seven, and both spaces have
eight members. The proof of linearity, centrality of the preimage
and the enlargement of $A$ continues as in e05:layers.

The old dimension argument took place on $|T|\le |C|$ labels before
the dimension estimate. For $d=\dim T$, a basis and all coefficients
are obtained from this table. The parity expansion has at most
$(2+d+d^2)^3$ terms before collecting repetitions, each of degree
at most six. At most $|C|$ strict enlargements are needed, with
$2^{3m}\le |C|$ at every stage. These were the additional bounds
used by this route.
