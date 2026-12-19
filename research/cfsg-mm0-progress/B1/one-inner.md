# B1. Excluding a pair with one nontrivial inner complement

## 1. Statement

Let \(G\) be a finite nonabelian simple group of odd order.
Suppose there are maximal subgroups
\[
       S=X\rtimes(U\rtimes B),\qquad T=Y\rtimes A,
\]
where \(X,Y\) are nilpotent normal Hall subgroups of \(S,T\),
respectively. Let \(B\) be of prime order \(q\), and \(A=C_X(B)\)
cyclic of order \(n>1\) and contained in \(S''\). Assume

1. \(C_Y(a)=B\le Y'\) for each \(a\in A^\#\).
2. \(U\) is nilpotent, acts on \(X\) with nontrivial abelian
   image, and admits the free action of \(B\) on \(U^\#\).
3. For \(F=X\times C_U(X)\), the sets \(F^\#,Y^\#\) have trivial
   intersections outside \(S,T\), respectively, and their unions
   of conjugates \(\mathcal F,\mathcal Y\) are disjoint.

**Theorem.** These hypotheses are impossible.

The last assumption is supplied by the normalizer test in
[the configuration reduction](configuration.md). We do not assume
a fixed-point-free cyclic subgroup of \(U\), any particular
structure of the Sylow subgroups of \(Y\), or that \(n\) is prime.

For each prime \(r\mid |X|\), its Sylow subgroup \(X_r\) is normal
in \(S\), Sylow in \(S\) and has normalizer \(S\) in \(G\), by
maximality and simplicity. It is Sylow in \(G\) by normalizer growth.
The same holds for the Sylow subgroups of \(Y\), in particular
\(Q=Y_q\). Thus the [fixed-row theorem](fixed-row.md) applies.
Use its notation \(\eta_{ij},R_i,C_j,Y_i,D,k,W_0,\mathcal W\).
In particular for \(i\ne0\) we have
\[
         Y_i=R_i-D R_0,\qquad |D|\ge 2n-1,\qquad
       \frac1{|G|}\sum_{z\notin\mathcal Y} L(R_0(z))
                        \le\frac{n}{1+(q-1)D^2}.                    \tag{1}
\]

## 2. A fixed linear character

Set \(C=C_U(X),\ L_0=U/C,\ u=|L_0|\). Then \(F\) is normal
in \(S\), and \(S/F=L_0\rtimes B\) with \(L_0\) abelian and
\(B\) acting freely on \(L_0^\#\) by the commutator bijection.
Call a linear character of \(F\) **regular** if its stabilizer
in \(S/F\) is trivial.

There exists a \(B\)-fixed linear character \(\lambda_j\) of
\(F\) with stabilizer exactly \(B\) in \(S/F\), restricting to
a nonprincipal character \(\beta_j\) on \(A\).
To see this consider for each \(r\mid |X|\)
\[
                  M_r=X_r/(X_r' X_r^r).
\]
The action of \(L_0\) on the product of these modules is faithful
by fixed-point lifting and the maximal subgroup argument of
[the core reduction, §2](core-reduction.md).
Its weights on each \(M_r\) over a splitting field are permuted
by \(B\), with every nontrivial weight in an orbit of length \(q\).
Such an orbit contributes at least one dimension of fixed points.
On the other hand \(C_{M_r}(B)\) is an image of the cyclic
\(r\)-part of \(A\), so has dimension at most one.
Thus when \(L_0\) acts nontrivially the moving submodule
\(V_r=[M_r,L_0]\) has dimension \(q\), with one orbit of distinct
weight lines and no other weights. It is irreducible under
\(L_0\rtimes B\). The complement \(C_{M_r}(L_0)\) has no
nonzero \(B\)-fixed points. Put \(V_r=0\) on any module where
the action is trivial.

Use a nonzero \(B\)-fixed functional on each nonzero \(V_r\)
and take the product of their inflated characters, made trivial
on the other summands and on \(C\). The fixed dual line pairs
nontrivially with the fixed line by averaging over \(B\).
The resulting character therefore has the required restriction
to \(A\), since at least one \(V_r\ne0\). Its stabilizer in
\(L_0\) is normal in \(L_0\rtimes B\), since \(L_0\) is abelian.
It acts trivially on every \(V_r\) by irreducibility of the dual,
so is trivial. This proves the assertion.

## 3. Regular linear characters are impossible

For a nonprincipal linear character \(\nu\) of \(F\), put
\[
                  H_\nu=\operatorname{Ind}_F^G(\nu-1).
\]
These characters are supported on \(\mathcal F\). Their
principal coefficients are \(-1\), and induction with trivial
intersections gives
\[
       [H_\nu,H_\mu]=qu+
                     \#\{h\in S/F:\nu^h=\mu\}.                      \tag{2}
\]
For the \(\lambda_j\) above and
\(\lambda_{-j}=\bar\lambda_j\) we have
\[
                      H_{\lambda_j}-H_{\lambda_{-j}}
                                     = C_j-C_{-j}.                  \tag{3}
\]
For clarity, this holds even though \(X\) need not be abelian.
Extend \(\lambda_j\) to \(FB\) by making it principal on \(B\),
and put \(I_j=\operatorname{Ind}_{FB}^G(\widetilde\lambda_j-1)\).
On inducing first to \(S\), the value on \(F\) is the sum of
\(u\) translates, giving \(1/q\) of the induction from \(F\).
The induced function vanishes on \(XU\setminus F\).
Every element of \(S\setminus XU\) is conjugate to one in
\(A B^\#\). Indeed its image modulo \(X\) can be conjugated
into \(B^\#\) by freeness on \(U^\#\), and by the cyclic action
argument of [the fixed-row proof, §2](fixed-row.md) its \(q\)-part
can then be conjugated into \(B\) by \(X\). The commuting
\(q'\)-part is in \(C_X(B)=A\).

At \(ab\in A B^\#\) there is just one returning \(FB\)-coset
in \(S\), by freeness on \(L_0^\#\). The value is
\(\beta_j(a)-1\). Thus trivial intersections on \(F^\#,W_0\)
give, as in [the supporting bounds, §1](support-characters.md),
\[
         H_{\lambda_j}-C_j+C_0=q(I_j-\eta_{0j}+1).
\]
The sets \(\mathcal F,\mathcal W\) are disjoint since \(q\nmid |F|\).
The same formula holds at \(-j\), and the left side of (3)
has squared norm \(2q\) by (2). The two orbits differ since
an odd group cannot exchange a character with its distinct
dual. Reducing modulo \(q\) and using the norm proves (3).

If \(\nu\) is regular, then \(H_\nu-H_{\bar\nu}\) is an
antisymmetric character of squared norm 2, supported in the
irreducible basis on a dual pair outside the array. Indeed any
nonzero array entry in the difference costs at least
\(\min(q,n)>2\), as in the fixed-row proof. For each sign the
difference \(H_{\lambda_{\pm j}}-H_\nu\) has squared norm \(q+1\)
and inner product \(-1\) with \(H_\nu-H_{\bar\nu}\) by (2).
At least one sign gives a nonzero coefficient at \(\eta_{0j}\)
by (3). As in [the reciprocal estimate, §5](paired-characters.md),
this requires one unit on each of the \(q\) rows of the array,
and the pair already costs one unit off the array. The array
part is therefore exactly \(\pm C_j\). Explicitly, the coefficients
have the form \(a_i+b_l\) by orthogonality to the induced
characters in (1) of the fixed-row proof, with \(a_0=b_0=0\).
Row zero then has a single nonzero entry at \(j\), and any
\(a_i\ne0\) would cost at least \(n-1\ge2\) entries in its row.

Pairing this difference with \(Y_i\) for \(i\ne0\) now gives
\(\pm(1-D)\) by (1), whereas the supports
\(\mathcal F,\mathcal Y\) are disjoint. This proves that there
is no regular linear character.

## 4. Independent scalar actions

We now exploit the absence of a regular linear character.

First \(C=1\). Otherwise take a nonprincipal linear character of
the nilpotent group \(C\) and multiply \(\lambda_j\) by it.
The stabilizer would still be contained in \(B\), by the
restriction to \(X\), but \(B\) acts freely on the nonprincipal
linear characters of \(C\) by the commutator bijection. Hence
\(U=L_0\) is abelian.

Every \(V_r\) is nonzero. If \(U\) acts trivially on \(M_r\),
then it centralizes \(X_r\) by fixed-point lifting. We have
\[
                             A\le S''\le(XU)' .                      \tag{4}
\]
Indeed \(S'\le XU\), so the projection of \((XU)'\) into
this direct factor \(X_r\) lies in \(X_r'\), and (4) forces
\(C_{M_r}(B)=0\) by fixed-point lifting. Taking any nonprincipal
linear character of \(M_r\) and multiplying \(\lambda_j\) by it
would then give a regular character since the stabilizer on the
moving factors is \(B\). The same argument excludes any nonzero
summand \(C_{M_r}(U)\) on an active factor, where the absence of
fixed points on this summand was proved in Section 2. Thus
\(M_r=V_r\) for all \(r\mid |X|\). In particular the primes
dividing \(n\) are exactly those dividing \(|X|\).

Let \(U_r^{\rm im}\) denote the image of \(U\) on \(V_r\), of
order \(u_r\). This image acts faithfully and nontrivially, and
\(B\) acts freely on its nonidentity elements. The split and
field alternatives of [the field proof, §§2–3](paired-field.md)
give a collection of functionals on \(V_r\) regular under
\(U_r^{\rm im}\), of size at least \((r-1)u_r\).
In the split case all \(q\) coordinates may be chosen nonzero,
giving \((r-1)^q>(r-1)u_r\) by the odd order bound. In the
field case all \(r^q-1\) nonzero functionals qualify, and
\(u_r\mid m_r=(r^q-1)/(r-1)\).

Taking products gives at least \(\prod_r(r-1)u_r\) characters
with trivial \(U\)-stabilizer, by faithfulness on the total
module. Each must be fixed by a conjugate of \(B\), since
otherwise it is regular in \(U\rtimes B\). There are at most
\(u\) conjugates, fixing at most \(\prod_r(r-1)\) products
each by the fixed dual lines. Since \(u\le\prod_r u_r\),
all inequalities are equalities. Consequently
\[
             U=\prod_{r\mid n} U_r^{\rm im},\qquad
             u_r=m_r=1+r+\cdots+r^{q-1},                           \tag{5}
\]
where the identification is by the action on the direct sum.
The action on each \(V_r\) is scalar multiplication in the
field of order \(r^q\).

## 5. Removing the deeper layers

For each \(r\mid n\) put \(H=X_r/X_r'\). Then \(H/rH=V_r\).
If \(H\) has exponent \(r^e\) with \(e>1\), multiplication by
\(r^{e-1}\) induces a nonzero module map \(V_r\to r^{e-1}H\),
an isomorphism by irreducibility. Multiplication by \(r^{e-1}\)
on the character group of \(H\) therefore has image the full
character group of \(V_r\). Indeed its image has cardinality
\(|r^{e-1}H|\), by counting the characters killing that subgroup,
and is killed by \(r\).

Lift the \(r\)-component of \(\lambda_j\) by this multiplication
and leave the other components unchanged. Every such lifted
character has stabilizer contained in the original \(B\), hence
every lift is fixed by \(B\) by absence of regular characters.
Taking their ratios gives a trivial \(B\)-action on the kernel
of multiplication by \(r^{e-1}\). This kernel contains the
entire dual of \(V_r\), on which \(B\) fixes only a line.
Hence \(H=V_r\).

Suppose \(X_r'\ne1\), and put
\[
             W_r=X_r'/([X_r',X_r](X_r')^r).
\]
This is nonzero by nilpotence, using the first nontrivial
commutator quotient \(X_r'/[X_r',X_r]\) and then reducing
modulo \(r\). Commutation gives an equivariant surjection
\(\bigwedge^2 V_r\to W_r\). In the resulting class-two quotient
of \(X_r\), the \(r\)-th power map also gives an equivariant
linear map \(V_r\to W_r\), since the commutator subgroup
has exponent \(r\) and \(r\mid r(r-1)/2\).

The scalar weights of \(V_r\) on a generator of \(U_r^{\rm im}\)
have exponents \(r^i\) for \(0\le i<q\) modulo \(m_r\), taking
the scalar itself as the primitive \(m_r\)-th root. These are
the conjugates under the field power map and are distinct by
(5). The weights on \(\bigwedge^2 V_r\) have exponents
\(r^i+r^j\) for \(i<j\), strictly between 0 and \(m_r\)
and different from all the \(r^k\). Thus the power map is zero.
The class-two quotient has exponent \(r\). But \(W_r\) has
nontrivial weights only, so it contributes at least one fixed
dimension for \(B\), in addition to the one on \(V_r\).
By fixed-point lifting the fixed subgroup has order at least
\(r^2\) and is an image of the cyclic \(C_{X_r}(B)\).
This is impossible at exponent \(r\). We have proved
\(X_r=V_r\) for all \(r\mid n\).

## 6. Density of the remaining element orders

If \(z\in G\) has order prime to \(n\), then \(R_0(z)\)
is an odd integer. For each \(j\), the value \(\eta_{0j}(z)\)
is fixed by power changes trivial on the \(n\)-th roots of
unity, by the array action. It is also fixed by those trivial
on the roots of order \(|z|\). The two groups of changes
generate the full group by the Chinese remainder calculation,
so the value is a rational algebraic integer. For each divisor
\(d>1\) of \(n\), all columns with \(\beta_j\) of order \(d\)
give the same value at \(z\), by changes fixing the \(|z|\)-th
roots. They occur \(\varphi(d)\) times, an even number. The
column of index zero contributes 1.

The proportion of elements with order not prime to \(n\) is at
most
\[
        \frac{(n-1)(q-1)}{nq}
                         +\frac1q\sum_{r\mid n,\ r\ {\rm prime}}
                                                  \frac1{m_r}.       \tag{6}
\]
Indeed if the order is divisible by \(r\mid n\), conjugate its
nonidentity \(r\)-part into \(X_r\). The element itself then
belongs to \(S\) by the trivial intersections of \(F^\#\).
Elements outside \(XU\) in \(S\) of such orders lie in
\(\mathcal W\) by Section 3. This gives the first term by
trivial intersections on \(W_0\). Inside \(XU\), an element
with nonidentity projection to \(U_r^{\rm im}\) cannot have order
divisible by \(r\). In that case it can be conjugated by
\(X_r\) to remove the translation in \(X_r\), since the projected
scalar minus 1 is invertible. The remaining direct factors
and \(U\) have order prime to \(r\). Thus for each prime the
elements to count are contained in a fraction \(1/(q m_r)\)
of \(S\), and taking all translates by conjugation gives (6).

For odd \(r=2i+1\) we have
\[
     1/m_r<1/r^2<1/(4i(i+1)).
\]
The finite sum in (6) is less than \(1/4\) by telescoping.
Also \(|\mathcal Y|/|G|<1/n\). Consequently the proportion of
elements outside \(\mathcal Y\) of order prime to \(n\) exceeds
\[
                       \frac{1-1/n-1/4}{q}\ge\frac5{12q}.
\]
Each contributes at least 1 to the sum in (1), whereas
\[
          \frac{qn}{1+(q-1)D^2}
            <\frac{3n}{2(2n-1)^2}\le\frac9{50}.
\]
This contradiction proves the theorem. \(\square\)

## 7. Arithmetic cost and source comparison

The modules and their weights are obtained by the finite
splitting and lifting procedures of
[the core reduction](core-reduction.md). Degree and cardinality
comparisons involve integers bounded by products and powers
of the group order, or the rational norms already used in
[the fixed-row proof](fixed-row.md). The last telescoping estimate
needs only indices through the group order. The choices in
Sections 4–5 can be traced in order of the primes dividing
\(|X|\), with internal multiplication, commutation and power
maps on quotient tables. This is a paper argument in \(I\Sigma_1\).

In [LocalTypesIIThroughV](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/LocalTypesIIThroughV.lean)
the trivial-inner case is Type V with additional alternatives.
Here only the underlying
[witnessed configurations](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Definitions/TheWitnessedPConfiguration.lean)
and the support assumptions in Section 1 are needed. In
particular Section 4 does not use the local Frobenius-type
predicate for \(XU\). The simultaneous full scalar calculation
and the count of orders prime to \(n\) work for composite \(n\).
