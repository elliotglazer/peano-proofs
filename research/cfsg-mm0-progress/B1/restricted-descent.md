# B1. Sylow descent with selected normalizer tests

This is the version of [the B4 Sylow descent](../B4/SylowDescent.md)
used in [the configuration proof, §6](configuration.md).
By that stage either there is no pair, or we have the elementary
pair and the order list of
[the ordered-pair theorem, §2](ordered-pair.md), with the
[split diagonal normalizer exclusion](split-packets.md).
Only maximal overgroups of the tested normalizers have been
specified.

Let \(l\) be the smallest prime at which some complement of
a member of \(\mathcal I\) has a noncyclic Sylow subgroup.
The assertion is that if \(r\le l\) and \(M\in\mathcal I\)
contains \(N_G(R)\) for a global Sylow \(r\)-subgroup \(R\),
then \(R\) belongs to the normal Hall core of \(M\).
This supplies the core placement needed in
[the Type I proof from local data](../B4/TypeIFromLocalData.md).

## 1. The smaller prime

Choose a least counterexample \(r\le l\).
In the paired case \(r\) differs from the two elementary core
primes \(p,q\), since their Sylow normalizers are themselves
maximal outside \(\mathcal I\). The Sylow \(R\) is external to
the core of \(M\), so is abelian of rank at most two by the
complement hypothesis. Section 2 of
[the Sylow descent](../B4/SylowDescent.md) now applies verbatim.
That section uses only \(M\), its full Sylow normalizer and
the minimality giving cyclic smaller Sylows in its complement.

In detail its conclusion gives \(x,d\in M\) of orders \(r,s^b\)
respectively with \(s<r,\ b\ge2\), such that \(d\) normalizes
\(\langle x\rangle\) nontrivially and
\(z=d^{s^{b-1}}\) commutes with \(x\).
Take a global Sylow \(s\)-subgroup \(L\) containing \(d\).
Choose an allowed maximal \(N\) over \(N_G(L)\) by the first
normalizer test. In particular \(L\le N\). We have made no
test at \(N_G(\langle z\rangle)\).

## 2. An ordinary maximal over the smaller normalizer

If \(N\in\mathcal I\), minimality of \(r\) gives \(L\le K_N\),
where \(K_N\) denotes the normal Hall core. We cannot have
\(x\in N\), since \([d,x]\) would then be a nonidentity member
of \(\langle x\rangle\cap K_N\), forcing \(x\in K_N\) and hence
\([d,x]=1\) by nilpotence. Thus \(C_G(z)\nleq N\).
Consequently the punctured core \(K_N^\#\) does not have
trivial intersections outside \(N\).

All primes of the complement of \(K_N\) in \(N\) are strictly
smaller than \(s\). In the exponent alternative of the local
Type I data they divide \(s-1\). In the abelian alternative the
free subgroup of equal exponent acts freely on the nonzero
vectors of the subgroup of \(L\) killed by \(s\), of dimension
one or two. Thus the odd primes of the complement divide
\(s^2-1\) and are smaller than \(s\) again. By choice of \(l\)
all Sylow subgroups of this complement are cyclic, so the
free subgroup of equal exponent is the whole complement.
Therefore \(N\) is split Frobenius.

By [the local packet theorem, §2](../B4/LocalPackets.md) at
the split maximal \(N\), we have
\(C_G(z)=J_z\rtimes C_{K_N}(z)\), with \(J_z\) of order
prime to \(|K_N|\). The prime \(r\) does not divide \(|K_N|\),
since otherwise \(N_G(R)\) would be a conjugate of \(N\),
forcing \(M\) to be that conjugate and \(r\) to be in its
core. Nor can \(r\) divide the complement order in \(N\)
since \(r>s\). In particular \(x\in J_z\).

The Sylow \(L\) is noncyclic. Otherwise \(N\) normalizes its
unique subgroup of order \(s\), so \(N_G(\langle z\rangle)=N\)
by maximality, putting \(x\) there. Thus \(W=C_L(z)\) is
noncyclic as well. If \(z\) is not central, use a central
order-\(s\) element together with \(z\).
The \(s\)-group \(W\) normalizes \(J_z\), so stabilizes a
nontrivial Sylow \(r\)-subgroup \(U\) there by counting
the Sylow subgroups, whose number divides \(|J_z|\).

The proper group \(H=N_G(U)\) contains \(W\) and a global
Sylow \(R_1\) at \(r\) containing \(U\), since \(R_1\) is
abelian. Its rank at \(s\) is at most two. Otherwise
[rank-three uniqueness, §5](rank-three.md) places \(H\)
in a conjugate of \(N\), since \(N\) contains a global Sylow
at \(s\), impossible since \(r\nmid |N|\).

Take a Hall \(\{s,r\}\)-subgroup \(H_0\) of the solvable \(H\).
It has a noncyclic Sylow at \(s\) and a global Sylow at \(r\).
Modulo \(O_r(H_0)\), its Fitting subgroup is an \(s\)-group
of rank at most two, as it is an image of a subgroup of a
Sylow \(s\)-subgroup with kernel of order prime to \(s\).
It admits no nontrivial automorphism of order \(r>s\) by
the two elementary sections of [the rank bound, §1](rank-three.md),
since odd primes dividing the general linear orders in
dimensions at most two over \(\mathbb F_s\) are at most \(s\).
Thus the image of every \(r\)-element centralizes the Fitting
subgroup, so is trivial. Hence the global Sylow at \(r\)
in \(H_0\) is normal there. This puts \(H_0\) inside a conjugate
of \(M\), impossible since \(s<l\) is external to the core
of \(M\) by \(d\)'s membership in its complement, and every
Sylow of \(M\) at \(s\) is therefore cyclic.

## 3. A paired maximal over the smaller normalizer

Otherwise let \(N\) be a member of the elementary pair up to
conjugacy, writing \(N=P\rtimes(U\rtimes B)\) in either
orientation. The prime \(s\) cannot be either elementary core
prime, because \(G\) has an element of order \(s^b\) with
\(b\ge2\). Hence \(L\) can be put into \(U\) by conjugation in
\(N\), and is its Sylow subgroup at \(s\). The split diagonal
case is excluded by [the split packet theorem](split-packets.md)
since \(N_G(L)\le N\). In all the remaining cases \(U\) is
cyclic by the order list, including the exceptional order 217.
In this position the prime-order group \(B\) normalizes
\(\langle d\rangle\) and \(\langle z\rangle\), acting freely
on their nonidentity elements.

Consider \(C=C_G(z)\), solvable and normalized by \(B\).
It contains both \(x,d\). Take a characteristic series of \(C\)
with elementary abelian factors, using the last nontrivial
derived group and iterating in the quotient. In the factor
where \(x\) has nontrivial image, the prime is \(r\) and
conjugation by \(d\) acts nontrivially. This factor has
dimension at most two because it is an image of a subgroup of
a global Sylow at \(r\), abelian of rank at most two.
Split the action of \(\langle d\rangle\) on the factor over
a field splitting the prime-to-\(r\) power polynomial.
Each nontrivial weight has orbit length \(|B|\ge3\) under
\(B\) by freeness on \(\langle d\rangle^\#\). This contradicts
the dimension bound and completes the proof.

The first alternative uses the packet calculation for a split
maximal, with no separate packet hypothesis. The arithmetic operations are
the finite prime tests, projections, characteristic series and
bounded splitting-field calculations used there. This variant
needs the smaller-prime normalizer test only at the Sylow
subgroup \(L\).
