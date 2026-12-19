# The action of elements of order greater than two

Continue [StrongDisplacements §3](StrongDisplacements.md).
Write $q=|A|=2^n\ge8$, $A=A_i$, $C=C_G(A)$, $N=N_G(A)$,
$L=N/C$. Every involution normalizing $A$ centralizes it
by Sylow conjugacy in $N$. We have $P\le N$, and $S=P\cap C$
is Sylow in $C$. The group $L$ is even and has no quotient
of order two. In particular it cannot act on $A$ by
semilinear maps of a one-dimensional space over
$k=\mathbf F_q$, since the scalars have odd order and the
field group is cyclic.

We finish the Suzuki and unitary alternatives. We will use
the line arguments proved earlier with the following precise
scope. Each $K_y$ is already the simple model on its line,
and every attached group on the line belongs to $K_y$.
For $j$ off the line, every $b\in A_j^\#$ has $yb$ with
involution power $ya$, where $a$ is attached on the line.
The pair of its point and $a$ is unique independently of
$b$: as $ya$ fixes $j$ it centralizes all of $A_j$, and
the converse in StrongBlocks §2 applies. Thus the projection
and complement argument of
[FixedLines §3](FixedLines.md) applies. Its proper group
test uses StrongDisplacements §3. An element fixing a line
pointwise centralizes every attachment there, since it
normalizes each and that attachment acts faithfully on
the line. These observations do not require $P=S$.

## 1. Square maps and the automizer

Here are two tests on a Sylow subgroup $S$ of $C$. Every
element of $L$ is supplied by $N_N(S)$ by Sylow conjugacy
in $C$. Suppose that the set $E$ of members of square one
in $S$ is a subgroup. In each application the set $D$ of
members of $S$ with square in $A$ is also a subgroup,
contains $E$, and the square map descends to
$$
                        D/E\longrightarrow A .
$$
The subgroups are preserved by $N_N(S)$. The following
two maps are each impossible.

**Suzuki square.** Take $n$ odd, $m=(n+1)/2$ and
$\theta=2^m$. Suppose $D/E=k$ additively and the map is
$x\mapsto x^{1+\theta}$ onto $A=k$. Write $\beta,\alpha$
for the additive permutations on $D/E,A$ induced by a
normalizer element. Then
$$
                 (\beta x)^{1+\theta}=\alpha(x^{1+\theta}).
$$
Write $\beta x=\sum_j c_j x^{2^j}$, with $0\le j<n$,
and similarly for $\alpha$. Such expansions follow by
the polynomial root bound and the number of binary
linear maps. In the left product the supports of the
digits of $\beta$ and $\beta^\theta$ must be disjoint:
a common position would give a nonzero single digit
after carrying, absent on the right. No other term
has that single digit. Here exponents on $k^\times$ are
read cyclically modulo $2^n-1$, and distinct singleton
and two-position supports give distinct residues since
$n\ge3$.

Now every ordered pair $i,j$ in the support of $\beta$
gives the two positions $i,j+m$ without cancellation,
since the two digit sets are disjoint. Thus
$j+m-i=\pm m\bmod n$. For distinct $i,j$ we would have
$j-i=-2m\bmod n$ and also $i-j=-2m\bmod n$, impossible
as $4m\equiv2\bmod n$. Therefore $\beta$ has one term,
and so does $\alpha$ since $x^{1+\theta}$ is bijective.
This places $L$ in the forbidden semilinear group.

**Unitary square.** Suppose $D/E=\mathbf F_{q^2}$ additively
and the map is the norm to $A=k$. Polarizing gives an
alternating nondegenerate form over $k$ on this plane.
The additive permutation $\beta$ on $D/E$ preserves the
vanishing of the form because its values are transformed
by $\alpha$. Hence $\beta$ takes each $k$-line to a
$k$-line. Explicitly in a basis $u,v$ and its image the
two coordinate actions are additive permutations fixing 1.
The line of $u+v$ makes them the same permutation $\sigma$,
and the lines of $u+cv$ give $\sigma(tc)=\sigma(t)\sigma(c)$.
Thus $\sigma$ is a field automorphism. Applying the norm
to $tu$ shows $\alpha$ is a scalar times $\sigma$ since
$t^2$ ranges through $k$. Again this is impossible.

## 2. Suzuki lines and the shear action

Let $f=q^2+1$. Use [SuzukiLines §§1–2](SuzukiLines.md) up
to its definition of $E$. To avoid confusing its Sylow
subgroup with ours, write $Q$ for the root group on the
chosen line, $R$ for a largest Sylow subgroup at two in
a pointwise line stabilizer through $i$, $r=|R|$,
$B=\Omega_1(Z(R))$, $y\in B^\#$ and
$$
          S_0=C_C(y)=Q\times R,\qquad E=A\times B.
$$
We have $r\ge2$. The other involution centralizers in
$C$ off $A$ have order at most $q^2r$. All involutions
of $R$ lie in $B$, $R^2\le B$, and $C_G(E)=S_0$.
These assertions use just the fixed-line observations
above and the root automorphism calculation of SuzukiLines
§1. In particular $E$ consists of all elements of square
one of $S_0$.

Use $M=N_C(E)$ in the translation argument of SuzukiLines
§2. Every two-element of $M$ fixes $A$ pointwise. The
translation labels of the $q$ lines $L_a=\Delta_{ya}$,
$a\in A$, restrict to identity on $A$ and have pairwise
disjoint kernels off identity. Thus each two-element of
$M$ induces a shear from $E/A$ into $A$: a fixed nonzero
coset gives an action by translations on the lines and
an invariant unordered pair, whose sum of labels is
injective on $E/A$. A shear fixing any member of $E-A$
is trivial by the same translation labels. The shears
in the image form a normal elementary Sylow subgroup
there and have order at most $q$.

Their order is either $1$ or $q$. Indeed the line-group
point stabilizer $(K_y)_i$ normalizes $E$ since it
normalizes $A$ and centralizes $B$. Its scalar action is
transitive on $A^\#$ and it fixes $y$. The evaluation
of the shears on $y$ is injective and invariant under
this scalar action. If the order is 1 then $S_0$ is
Sylow in $C$, since any larger Sylow subgroup through
it would enlarge its normalizer and therefore normalize
the characteristic subgroup $E$ by elements outside
$S_0$. But then the set of elements with square in $A$
is $D=Q\times B$, and $D/E$ gives the Suzuki square of
§1. This excludes the trivial case.

With all shears present $M$ has normal Sylow subgroup
of order $q^3r$, since its kernel on $E$ is $S_0$.
It is Sylow in $C$. Indeed any stabilizer off $i$ in a
Sylow subgroup of $C$ has order at most $r$: a nontrivial
one preserves the unique line through the pair supplied
by any of its involutions and acts by root elements fixing
a second point there. Thus it fixes the line pointwise.
Now $d-1=q^3(q^2-q+1)$ by StrongBlocks (3). Counting
orbits off $i$ gives $|S|\le q^3r$. Choose $P$ through
the indicated subgroup, so $S$ is that subgroup.

## 3. A fixed coset in the Suzuki case

SuzukiLines (3)–(5) apply with $S,S_0$ in place of its
$P,P_0$. Indeed $S$ is the unique Sylow subgroup in
$N_C(E)$, normalized by the pair torus on $L_y$. The
subgroups $Q\times B$ and $A\times R$ are normal in $S$
by the square and centralizer tests there, so $R^2\le B$
is normal in $S$ and the free shear action on $E-A$
forces $R^2=1$. Thus $B=R$. The torus weights on
$S_0/E,S/S_0,E/A$ are respectively $1,1+\theta,0$
in multiplicative exponents. The commutator and square
argument of SuzukiLines §3 therefore gives one of

1. $S/A$ elementary abelian,
2. $q=8$ and all involutions of $S$ contained in $E$.

In the second alternative the first paragraph of
SuzukiLines §4 suffices: the nonzero commutator
$\bigwedge^2(S/S_0)\to S_0/E$ forces the square
$S/S_0\to S_0/E$ to be bijective by polarization
and transitivity.

The number of nonidentity cosets of $A$ in $S$ consisting
of involutions is odd. For alternative 2 it is $r-1$.
For alternative 1 use squares on $S/A$, a quadratic map
to $A$ since $[S,S]\le A\le Z(S)$. Its $n$ binary
coordinate polynomials $F_j$ have degree at most two in
$2n+\log_2 r$ variables, as also follows by collecting
the square of a product of basis lifts. The parity of
the number of common zeros is the sum over the binary
cube of $\prod_j(1+F_j)$. Every monomial misses at least
one variable, so the sum is zero. Removing the zero
vector proves the odd assertion.

Since $P$ normalizes $S$ it fixes at least one such coset
$uA$. The $S$-orbit of $u$ fills $uA$: its size is at
least $q$ by the centralizer bound $q^2r$, and the
coset is $S$-invariant. Thus $P=S C_P(u)$. The action
of $C_P(u)$ on $A$ normalizes the scalar action of the
point stabilizer of $K_u$, since it preserves the line
of $u$ and $i$. The normalizer of the scalars is
semilinear, by conjugating the field generated by them.
Its order $n(q-1)$ is odd. Hence $P=S$, impossible.

## 4. Unitary lines

Let $f=q^3+1$. Use [UnitaryLines §§1–3](UnitaryLines.md).
The proper group generated on the set $\Lambda$ in §2
there is covered by StrongDisplacements §3, and the
line and complement arguments in this note give exactly
the remaining inputs. In particular the calculation is
inside $C$ at two-point stabilizers and does not assume
$P=S$.

The reflection case is excluded by
[UnitaryOverlap §§1–2](UnitaryOverlap.md), which uses
normalizer growth inside $C$ and gives $q=4$, whereas
$q\ge8$. In the absence of reflections put
$E=A\times\langle y\rangle$ for $y$ fixing $i$ in $Y$.
The centralizer $C_G(E)=C_C(y)$ has unique Sylow subgroup
$S_0=Q\times\langle y\rangle$ of order $2q^3$, with $Q$
the unitary root group at $i$ on $L_y$.

The induced group of $N_C(E)$ on $yA$ consists of
translations. Evaluation at $y$ is faithful on this
image. As in §2 it is invariant under all scalars on
$A$ from $(K_y)_i$, hence has order 1 or $q$. In the
former case $S_0$ is Sylow in $C$ by the normalizer
condition since $E$ is characteristic in $S_0$.
With $D=S_0$ its square on $D/E$ is precisely the
unitary square of §1, impossible.

Thus $N_C(E)$ has 2-part $2q^4$, which is the full
2-part of $C$ by counting $S$-orbits off $i$ using
$d-1=q^4(q^2-q+1)$ and the second stabilizer bound two.
Now [UnitaryLines §4](UnitaryLines.md) from its assertion
of Sylow uniqueness onward applies with $S,S_0$ in
place of its $P,P_0$. To check the second application
there to an arbitrary involution $u\in S-A$, $S/A$
has already been proved elementary, so
$|C_S(u)|\ge2q^3$. The centralizer bound gives equality
and $C_S(u)$ is the full normal Sylow subgroup in
$C_C(u)$. Thus $S$ normalizes $A\times\langle u\rangle$
and supplies all translations on $uA$. The argument
giving uniqueness and torus normalization repeats
inside $C$. The intrinsic polar rank subspace and
the last norm calculation of UnitaryLines §4 now
give its contradiction. This finishes all cases.

## 5. Conclusion

We have proved the reduction of StrongLocal §1. A nonzero
elementary abelian strongly closed $A$ in a Sylow 2-subgroup
of a finite nonabelian simple group is central in that
Sylow subgroup, and consists of all its elements of square
one by the central result. A nonidentity **abelian**
strongly closed subgroup has the same conclusion. Apply
the elementary assertion to its subgroup of elements of
square one. In the abelian Sylow alternatives the Sylow
subgroup is elementary. In the Suzuki and unitary models
the quotient of the root group by its center is irreducible
under the pair torus, by its scalar order as in FixedLines
§2. Any larger strongly closed abelian subgroup would
project onto that quotient and thus be the full nonabelian
root group.

The polynomial parity calculation can also be made by
expanding each of the $n$ coordinate functions with at
most $(2n+\log_2 r+1)^2$ terms and summing on a binary
space of size at most $|G|$. All linear maps and
normalizers above are on the indicated section tables,
and the smaller simple quotients use the single induction
of StrongLocal §1.
