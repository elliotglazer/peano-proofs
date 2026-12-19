# Odd fusion on a binary space

## 1. Two results on odd linear groups

We use the odd-order theorem of Part I. For a binary space
$A$ call $\alpha$ a **rotation on $V$** if
$$
       A=V\oplus C_A(\alpha),\qquad
       V=[A,\alpha],\quad \dim V=s\ge2,
$$
and $\alpha$ is transitive on $V^\#=V-\{0\}$. Its action
there is a Singer cycle, so its order is $2^s-1$. The fixed
summand is part of the data. We prove two assertions.

* A transitive group of odd order on the nonzero vectors
  of a binary space of dimension $r$ is contained in the
  semilinear group of a one-dimensional space over
  $\mathbf F_{2^r}$.
* Let $\alpha,\beta$ be rotations in an odd linear group
  on $A$. If they commute, their moving summands are equal
  with equal fixed summands, or each moving summand is
  fixed pointwise by the other operator. If they do not
  commute, the sum of the two moving summands has dimension
  three. On this sum the generated group is the semilinear
  group of order 21, fixing a complement pointwise.

The second assertion permits different moving dimensions.
The possibility of a three-space is important for a Sylow
eight. In higher rank we shall distinguish that action from
an actual component on a two-space.

## 2. Odd transitive groups

Let $L\le\operatorname{GL}_r(2)$ be odd and transitive on
the nonzero vectors of $A$. It is soluble. Every abelian
normal subgroup acts as scalars over a finite field. Indeed
its action is semisimple and its isotypic summands over the
binary field are permuted by $L$. If two were present, the
union of the nonzero vectors in individual summands would
be invariant and proper, by adding vectors from two different
summands. Thus there is a single type. The commutative algebra
generated in the faithful action is a field, since it acts
on copies of one simple module and is faithful there. In
particular every abelian normal subgroup is cyclic.

Take $D$ maximal among abelian normal subgroups and put
$C=C_L(D)$. Then $D\le Z(C)$. Any characteristic abelian
subgroup of $C$ belongs to $D$, by maximality applied to
their product. Suppose $P$ is a nonabelian Sylow $p$-subgroup
of the Fitting subgroup of $C$. It is characteristic in $C$.
Write $Z=Z(P)$, and let $W/Z$ be the elements killed by $p$
in $Z(P/Z)$. This is nontrivial and elementary abelian.
The center of $W$ is characteristic in $C$, hence contained
in $D$ and central in $P$. Thus $Z(W)=Z$.

The commutator form on $W/Z$ is nondegenerate alternating
over $\mathbf F_p$, with values in the order-$p$ subgroup
of $Z$. Indeed $W'\le Z$, $W^p\le Z$, and the center
calculation gives the radical. Write $\dim(W/Z)=2a$.
Take $K=\mathbf F_2[D]$ of degree $d$, so $d\ge2$ since
$D$ contains a scalar of order $p$. The group $W$ acts
linearly over $K$. An isotropic $a$-space lifts to an
abelian subgroup, which has simultaneous eigenvectors
over a finite extension. Translating one weight by $W$
gives $p^a$ distinct weights by nondegeneracy and the
nonidentity scalar in the value group. Hence
$$
                             r\ge d p^a.
$$
We use here only the diagonalization and finite scalar
extensions of [I, Chapter 3](../../OddOrder/03-characters.tex).

There is a noncentral element of order $p$ in $W$. The
$p$-th power map on $W/Z$ to $Z/Z^p$ is linear since $p$
is odd and $W'$ has exponent $p$. Its kernel has dimension
at least $2a-1$. Take a nonzero member there and correct
the lift by a central element. For such an element $w$ the
$p$ eigenvalues occur with equal multiplicities. Conjugation
in $W$ multiplies $w$ by every central scalar of order
dividing $p$. In particular it has a nonzero fixed vector
and the eigenspaces have binary dimension $r/p$, since
the eigenvalues are in $K$.

The conjugates of $w$ in $L$ are in $W-Z$. Over a single
projective line of $W/Z$ all candidates are nonzero powers
of one lift times scalars, so their fixed vectors belong
to at most $p$ such eigenspaces. Transitivity would imply
$$
                2^r-1\le
             \frac{p^{2a}-1}{p-1}\,p\,(2^{r/p}-1).
$$
But
$$
     2^{r(1-1/p)}
       \ \ge\ 4^{p^{a-1}(p-1)}
       \ >\ (3/2)p^{2a}.
$$
For $a=1$ check $p=3$ and increase the integer $p$ one
step at a time. Increasing $a$ multiplies the middle
term by at least $4^{(p-1)^2}>p^2$. This contradicts
the preceding bound even at $p=3,a=1$.

The Fitting subgroup of $C$ is therefore abelian, hence
central in $C$. By self-centralization of the Fitting
subgroup in a soluble group we have $C=D$. The action
of $L$ on $K$ now gives $|L|\le d(2^d-1)$ with $d\mid r$.
If $d<r$, then $d(2^d-1)<2^{2d}-1\le2^r-1$, impossible
by transitivity. Hence $d=r$ and $L$ has the stated
semilinear action.

## 3. The two moving summands

Let $V=[A,\alpha]$, $W=[A,\beta]$, $T=V+W$ and
$Y=\langle\alpha,\beta\rangle$. We have $T=[A,Y]$,
since the indicated sum is invariant under both operators
and they act trivially on the quotient. Thus $A$ is the
direct sum of $T$ and its $Y$-fixed space by odd averaging.
If $\alpha,\beta$ commute then each preserves the other's
moving summand. Whenever $\beta$ moves any vector of $V$,
the nonzero subspace $[V,\beta]$ is $\alpha$-invariant
in $V$ and $\beta$-invariant in $W$, hence equals both.
The same holds with the letters interchanged, and in the
equal case both fixed summands are $C_A(Y)$.

Suppose henceforth that they do not commute. Then $T$ is
irreducible under $Y$. Indeed decompose it into irreducible
summands by averaging. Each generator acts nontrivially on
only one summand by irreducibility on its own moving space.
If these are different summands the two actions commute.
There can be no fixed summand inside $T$.

When $V\cap W\ne0$ the action on $T^\#$ is transitive.
One orbit contains $V^\#$ and $W^\#$ by the common vector.
In each coset of $V$ the set $W$ has at least two members,
so in each nonzero coset that orbit contains a vector
moved by $\alpha$. All moved vectors of that coset are
in the same orbit under $\alpha$. Hence any remaining
orbit consists of fixed vectors of $\alpha$, impossible
since its span must equal $T$.

Now suppose $T=V\oplus W$. In these coordinates $\alpha$
fixes the second coordinate and its fixed vectors are
$(L y,y)$ for a linear map $L:W\to V$. Similarly the
fixed vectors of $\beta$ are $(x,M x)$ for $M:V\to W$.
Both maps are nonzero by irreducibility. Interchange the
letters to arrange $|V|=k\ge |W|$.

Suppose $k\ge8$. Use the bipartite graph with rows $y\in W$
and columns $x\in V$, joining them when
$$
                        x\ne L y,\qquad y\ne M x.
$$
If $M$ has rank at least two, each row has at least
$3k/4-1>k/2$ neighbors. If $M$ has rank one there is a
row outside its image with $k-1$ neighbors and every row
has at least $k/2-1\ge3$ neighbors. Thus all rows are
connected in either case. Each column has at least
$|W|/2-1\ge1$ neighbors since $L\ne0$. The graph is
connected. Within a row all vectors moved by $\alpha$
form one orbit, and within a column the same holds for
$\beta$. The edges identify these orbits throughout.
Every nonzero vector is moved by at least one generator,
so $Y$ is transitive.

If $k=4$, the dimension is four. An irreducible odd group
on this space is abelian. To see this, take a nonidentity
abelian normal subgroup by solubility. Its isotypic
summands are permuted transitively by irreducibility and
are of equal dimension. Their number is odd and divides
four, so again the subgroup generates a field of scalars.
Its degree is two or four and the odd group acts trivially
on it. Degree four gives a cyclic group, and in degree two
we have an odd subgroup of $\operatorname{GL}_2(4)$ of
order dividing 45. With no prime five this group is
abelian by its order. Otherwise its Sylow five is normal
by the Sylow count, and central since its automorphism
group is a 2-group. An element of order five acts
irreducibly over the four-element field and has cyclic
centralizer, proving the assertion. Thus this last case
cannot give the two noncommuting generators.

## 4. Reading the dimension

We have transitivity on $T^\#$ in every remaining case.
Put $r=\dim T$. By §2, $Y$ acts semilinearly on the
one-dimensional space of order $2^r$. Any operator
fixing a nonzero vector is a pure field change in a
basis using that vector, so its order divides $r$.
An operator of order $2^r-1$ is a scalar. Indeed if
its field projection has order $e>1$, its $e$-th
power is scalar over the fixed field and its order
is at most $e(2^{r/e}-1)<2^r-1$.

Let $s$ be the larger of the moving dimensions. If
$s<r$ and $s\ge3$, then $2^s-1>2s\ge r$, which is
impossible. For $s=2<r$ the order three must divide
$r\le4$, giving $r=3$. If $s=r$, both moving spaces
cannot have dimension $r$ since scalars commute.
For the smaller moving dimension $j<r$ the corresponding
operator has order $2^j-1$, with fixed-space dimension
$r/(2^j-1)$. Hence $j\ge2r/3$ and $2^j-1\le r$,
forcing $j=2,r=3$. In dimension three the odd semilinear
group has order 21, every proper subgroup is abelian,
and the conclusion follows.

All arguments use finite-dimensional decompositions and
groups of operators on at most the given vector space.
The weight calculation of §2 needs only enough roots
of unity to split the indicated abelian group, with
the finite bound in I.3. Basis choices, graph paths on
the two finite coordinate sets, and the integer-power
comparisons use the bounds of I.1.
