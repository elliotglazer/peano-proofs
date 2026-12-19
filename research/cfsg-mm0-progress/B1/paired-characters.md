# B1. The character estimate for reciprocal elementary cores

**Scope.** This is a paper proof in the arithmetic framework of
Peano Proofs. It supplies the character
estimate (R) in [the ordered-pair argument](paired-field.md).
In particular (R) can be removed from that result's hypothesis list
when the reciprocal elementary cores below are available. The
production of the reciprocal cores is a separate problem.

## 1. Hypotheses and conclusion

Suppose \(G\) is a finite perfect group of odd order \(g\). Let
\(p,q\) be distinct odd primes in either order. Suppose we have
subgroups
\[
      S=P\rtimes(U\rtimes B), \qquad
      T=Q\rtimes(V\rtimes A)
\]
with the following properties.

* \(P,Q\) are elementary abelian of orders \(p^q,q^p\), respectively.
  The subgroups \(A\le P,\ B\le Q\) have orders \(p,q\).
  Assume \(C_P(B)=A,\ C_Q(A)=B\).
* \(U,V\) are nontrivial abelian groups of orders respectively prime
  to \(p,q\). The actions of \(B\) on \(U^\#\) and \(A\) on \(V^\#\)
  are free. The action of \(U\rtimes B\) on \(P\) is irreducible,
  and \(U\) acts nontrivially. The reciprocal assertions hold for
  \(V\rtimes A\) on \(Q\).
* Write \(C=C_U(P),\ C'=C_V(Q),\ F=P\times C,\ K=Q\times C'\).
  The punctured subgroups \(F^\#, K^\#\) have trivial intersection
  with their respective conjugates outside \(S,T\), respectively.
  Here \(X^\#=X\setminus\{1\}\). Both \(F,K\) are normal in their
  displayed semidirect products.

Put \(D=U/C,\ u=|D|,\ c=|C|,\ D'=V/C',\ v=|D'|\).
An \(S\)-witness means a linear character \(\lambda\) of \(F\),
nonprincipal on \(P\), inducing irreducibly to \(S\). Define a
\(T\)-witness reciprocally.

**Theorem.** Both sides cannot have witnesses. If \(S\) has a
witness, then \(C'=1\), \(v=(q^p-1)/(q-1)\), and
\[
              \boxed{\displaystyle
              \frac{q-2}{q-1}(1-q^{1-p})\frac{p^{q-1}}q
                  <\frac{u}{c}.}                                    \tag{1}
\]
The statement is symmetric under interchanging the sides. The source
comparison at the end spells out the use of the theorem.

The proof uses four elementary ingredients. The orbit of a regular
linear character and its dual produces an irreducible pair of \(G\).
Induction from \(A B\) gives an array of signed irreducibles. A norm
calculation identifies one column with the first pair off the
conjugates of \(F\). Integer multiplicities on \(F\) and \(K\) then
give (1).

## 2. Ordinary character arithmetic

Use the ordinary character result of
[Peano Proofs §27](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex#L4704-L4785).
Take all character values in \(E=\mathbb Q[\zeta_{4g}]\), and let
the bar invert the chosen root. For \(z\in E\), use
\[
             L(z)=\frac1{[E:\mathbb Q]}
                       \operatorname{Tr}_{E/\mathbb Q}(z\bar z).
\]
It is the rational squared norm from
[the noncovering argument, §4](odd-order.md). In particular it is
positive for \(z\ne0\). Write \([f,h]\) for normalized character
inner products. The values of these pairings on virtual characters
are integers. On summing \(L\) of a virtual character over its group
the result is the group order times the ordinary norm squared.
Induction and restriction are adjoint by changing variables in the
finite coset sum.

**Lemma 2.1.** If \(0\ne z\in\mathbb Z[\zeta_{4g}]\), then \(L(z)\ge1\).

*Proof.* Use the rational trace pairing
\(\operatorname{Tr}(x\bar y)/[E:\mathbb Q]\) and choose an orthogonal
rational basis \(e_i\) by elimination. Multiplication \(M_z\) by \(z\)
has nonzero integral determinant in the power basis, since the
cyclotomic polynomial is monic integral. Its adjoint is multiplication
by \(\bar z\). Put \(a_i=L(ze_i)/L(e_i)>0\). Orthogonalizing the
vectors \(ze_i\) can only shorten them, and gives the Gram determinant
bound \(\prod_i a_i\ge\det(M_z)^2\ge1\). Also
\(\sum_i a_i=\operatorname{tr}(M_{\bar z}M_z)\). For a list of positive
rationals of product at least 1, replace any pair \(a<1<b\) by
\(1,ab\). This preserves the product and decreases the sum by
\((1-a)(b-1)\), decreasing the number of entries different from 1.
The final sum is at least the list length. Dividing the original sum
by that length proves the claim. \(\square\)

We also use two facts from the same finite character construction.
No nonprincipal irreducible of an odd-order group is self-dual.
Indeed inversion fixes just the identity class, and the trace of
inversion on the class functions is also the number of self-dual
irreducibles. Further, every automorphism of \(E\) permutes the
irreducible characters. The recognition test from §27 is preserved
by changing the primitive root, since degrees are integers, the bar
commutes with the change, and the class-sum multiplication constants
are integers. These changes preserve degrees and all signs of signed
irreducibles.

## 3. Three disjoint supports

Let \(W=A\times B\), \(W_0=A^\# B^\#\), and let
\(\mathcal F,\mathcal K,\mathcal W\) denote the unions of the
\(G\)-conjugates of \(F^\#,K^\#,W_0\), respectively.
The sets are pairwise disjoint.

Indeed \(q\nmid|U|\) and \(p\nmid|V|\) by the free actions, so
no element of \(F\) or \(K\) can have order \(pq\). If
\(x\in F^\#\cap (K^\#)^a\), then \(F\le C_G(x)\le T^a\), using
abelianness and trivial intersections. This would put \(P\) in a
group whose \(p\)-part is just \(p\), impossible.

The set \(W_0\) consists exactly of the generators of \(W\).
Its normalizer is \(W\). An element normalizing \(W\) normalizes
the characteristic subgroups \(A,B\), hence lies in \(S\) by the
trivial intersections for \(F^\#\). But \(N_S(B)=AB\). In the
quotient \(U\rtimes B\) the normalizer of \(B\) equals \(B\) by
freeness, and an element of \(P\) normalizing \(B\) centralizes it.
Two intersecting conjugates of \(W_0\) thus coincide, and any
conjugator returning a generator to \(W_0\) lies in \(W\).

We shall use repeatedly the following induction calculation. If
\(X\subseteq M\) has trivial intersections outside \(M\) and is
\(M\)-invariant, then induction from \(M\) to \(G\) of a class
function supported on \(X\) gives that same value on \(X\) and
zero off its conjugates. This follows directly by counting the
returning conjugators. The squared norm is preserved by the
\([G:M]\) disjoint translates. In particular this holds for
\((W,W_0),(S,F^\#),(T,K^\#)\).

## 4. An integral array on \(W_0\)

Enumerate the characters of \(B,A\) as \(\alpha_i,\beta_j\),
respectively, using indices modulo \(q,p\) and taking powers of
chosen generators. Index 0 denotes the principal character. For
\(i,j\ne0\) form
\[
                  X_{ij}=\operatorname{Ind}_W^G
                               ((\alpha_i-1)(\beta_j-1)).
\]
Its principal coefficient is 1, and Section 3 gives
\[
              [X_{ij},X_{kl}]=(1+[i=k])(1+[j=l]).
\]

**Lemma 4.1.** There are \(pq\) mutually orthogonal signed irreducibles
\(\eta_{ij}\) of \(G\) with \(\eta_{00}=1\), satisfying
\[
  X_{ij}=\eta_{ij}-\eta_{i0}-\eta_{0j}+1,\qquad
  \eta_{ij}(ab)=\alpha_i(b)\beta_j(a)
       \quad(a\in A^\#,\ b\in B^\#).                                 \tag{2}
\]
Power changes of the cyclotomic root act on the indices in the
prescribed way.

*Proof.* Each \(X_{ij}-1\) has exactly three distinct signed
nonprincipal constituents, by its integral squared norm 3.
The power changes act transitively on the nonzero index pairs, since
one can prescribe independent nonzero residues modulo \(p,q\) by
the Chinese remainder calculation and a unit residue at all other
primes dividing \(4g\). A constituent never occurs with opposite
signs in two triples. Otherwise transport one triple to the other.
The latter would have two oppositely signed entries of equal degree.
Evaluating \(X_{ij}\) at 1, where it vanishes, forces the last entry
to be a nonprincipal character of degree 1 up to sign. This contradicts
perfectness. Here the two entries must be distinct, since the triple
itself has no repeated underlying irreducible.

Consequently the intersection sizes of the signed triples are 1 for
two distinct cells in the same row or column, and 0 when both indices
differ. In any cell the entries shared along the row and those shared
along the column are disjoint. By transitivity their respective counts
are constant, both positive, with sum at most 3. Neither count can
be 2. For example, if it were 2 along a row, the corresponding
two-element sets would be distinct and pairwise intersecting, with
each element occurring at least twice. Two such sets can be written
\(\{x,y\},\{x,z\}\). A family all containing \(x\) cannot repeat the
other entries. Otherwise it contains \(\{y,z\}\) and no further set.
Three sets are impossible because the row length \(p-1\) is even.
The column argument is identical with \(q-1\).

Each row therefore has a common entry \(-\eta_{i0}\), each column
has a common entry \(-\eta_{0j}\), and each cell has one private
entry \(\eta_{ij}\). This gives the first equality in (2). The
construction by intersections also gives the asserted power action.

For the values in (2), fix a signed character \(\eta_{ij}\) and let
\(n_{kl}\) be its integral restriction coefficients at
\(\alpha_k\beta_l\) on \(W\). Pairing with \(X_{kl}\) shows that
\(n_{kl}-n_{k0}-n_{0l}+n_{00}\) agrees with the same difference for
the array supported with value 1 at \((i,j)\) alone. Subtracting
that array thus leaves entries of the form \(a_k+b_l\), whose
character sum vanishes on \(W_0\). This proves (2). \(\square\)

Two consequences will be useful.

* If a virtual character \(Z\) is supported away from \(\mathcal W\)
  and \([Z,1]=0\), then its coefficients
  \(z_{ij}=[Z,\eta_{ij}]\) satisfy
  \(z_{ij}=z_{i0}+z_{0j}\), \(z_{00}=0\).
  If any \(z_{0j}\ne0\), each row has a nonzero entry, costing at
  least \(q\) in the squared norm. Equality in this cost forces
  precisely a column of entries all equal to one sign, with zeros
  elsewhere. Indeed row 0 then has exactly one entry \(\pm1\).
  Any nonzero \(z_{i0}\) would give at least \(p-1\ge2\) nonzero
  entries in that row. There is a reciprocal conclusion for a
  nonzero \(z_{i0}\).
* On restricting \(\eta_{ij}\) further to \(A\), the difference of
  its coefficients at \(\beta_k,\beta_l\) is congruent to
  \([j=k]-[j=l]\) modulo \(q\). This follows by summing the
  preceding \(n\)-array over the \(q\) row indices. The corresponding
  difference on \(B\) is \([i=k]-[i=l]\) modulo \(p\).

## 5. From a witness to a full column

Every character of \(A\) has a unique \(B\)-fixed extension to
\(F\), denoted by \(\lambda_j\) for \(\beta_j\). Indeed
\(F=C_F(B)\times[F,B]=A\times[F,B]\).
For a generator \(b\) of \(B\), the endomorphism \(b-1\) in
additive notation has kernel \(A\) and image \([F,B]\).
Their intersection is zero by applying \(1+b+\cdots+b^{q-1}\)
and using \(q\nmid|F|\). This proves the direct product claim.
All other characters lie in \(B\)-orbits of length \(q\) with
constant restriction to \(A\). Consequently, for
\(\mu_Z(\nu)=[Z|_F,\nu]\), the second consequence of Lemma 4.1 gives
\[
     \mu_{\eta_{ij}}(\lambda_k)-\mu_{\eta_{ij}}(\lambda_l)
                     \equiv [j=k]-[j=l]\pmod q .                    \tag{3}
\]

For \(j\ne0\), the stabilizer of \(\lambda_j\) in \(J=S/F=D\rtimes B\)
is exactly \(B\). Its stabilizer inside \(D\) is normal in \(J\)
since \(D\) is abelian and \(B\) fixes \(\lambda_j\). The latter
restricts to a nontrivial character of \(P\), hence a nonzero dual
vector. The fixed subspace of this normal stabilizer on the dual
is invariant under \(J\), so is the whole dual by irreducibility
(take annihilators). Faithfulness of \(D\) on \(P\) gives the
assertion. Thus the associated orbit has size \(u\).

For any nonprincipal linear character \(\nu\) of \(F\), put
\[
       Y_\nu=\operatorname{Ind}_F^G(\nu-1),\qquad f=[S:F]=qu .
\]
It is supported on \(\mathcal F\) and has principal coefficient
\(-1\). For two such characters the Gram formula is
\[
       [Y_\nu,Y_\xi]=f+\#\{j\in J:\nu^j=\xi\}.                        \tag{4}
\]
To see this, restrict to \(F\) and sum the \(f\) returning conjugates
using the trivial intersection condition. Then use induction and
restriction adjointness. No nonprincipal \(\nu\) is conjugate to
\(\bar\nu\), since a group of odd order cannot exchange the two.

Let \(\lambda\) be a witness. Its stabilizer in \(J\) is trivial
by the restriction calculation in [§3 of the field argument](paired-field.md).
It is therefore in a different orbit from every \(\lambda_j\).
By (4), \(Y_\lambda-Y_{\bar\lambda}\) has norm squared 2. Its
antisymmetric integer coefficients give
\[
                      Y_\lambda-Y_{\bar\lambda}=\rho-\bar\rho
\]
for a nonprincipal irreducible \(\rho\) of \(G\). Neither \(\rho\)
nor \(\bar\rho\) occurs in the signed array of Lemma 4.1, since a
nonzero coefficient there would cost at least \(\min(p,q)>2\).

Fix any \(k\ne0\). For \(j=k,-k\) put \(Z_j=Y_{\lambda_j}-Y_\lambda\).
By (4) the squared norm is \(q+1\) and
\([Z_j,\rho-\bar\rho]=-1\). The two coefficients
\([Z_k,\eta_{0k}]\) and \([Z_{-k},\eta_{0k}]\) differ by 1 modulo
\(q\) by (3). Choose one of the two \(Z_j\) where this coefficient
is nonzero. The array costs at least \(q\) in squared norm, and the
pair \(\rho,\bar\rho\) costs at least 1. Hence equality holds in
both bounds. The first consequence of Lemma 4.1 gives
\[
              Z_j=\epsilon\sum_i\eta_{ik}+\delta\rho_*,
        \qquad \epsilon,\delta\in\{1,-1\},\
               \rho_*\in\{\rho,\bar\rho\}.                            \tag{5}
\]
The index \(k\), rather than the choice \(j=\pm k\), specifies the
column.

If a witness existed on the \(T\)-side as well, it would supply
the reciprocal row relation with a nonprincipal irreducible
\(\tau_*\) outside the array. Its pair differs from
\(\rho,\bar\rho\), by orthogonality of the two antisymmetric
differences supported on \(\mathcal F,\mathcal K\). The inner product
of the two relations is then \(\pm1\), from the single common cell.
But their supports are disjoint. This contradiction proves that
the two sides cannot both have witnesses.

The orbit count and two linear alternatives of
[paired-field.md, §§2–3](paired-field.md) do not use the order
relation on \(p,q\) or the hypothesis on \(t\). Applied to \(T\)
with no witness, they give \(C'=1,\ K=Q,\ v=(q^p-1)/(q-1)\).

## 6. Lower bounds on the two supports

For an abelian group \(L\) and a virtual character \(Z\) with
restriction multiplicities \(m_a\), orthogonality gives
\[
  \sum_{x\in L^\#}L_E(Z(x))=|L|\sum_a m_a^2-(\sum_a m_a)^2
                         =\sum_{a<b}(m_a-m_b)^2,                       \tag{6}
\]
where \(L_E(z)=L(z)\) denotes the rational norm of Section 2.
If two disjoint sets of \(d\) characters have respective constant
integer multiplicities differing by at least 1, (6) is at least
\(d(|L|-d)\). The two sets contribute \(d^2\) to the bound. Each
remaining entry differs from at least one of the two values and
adds at least \(d\).

Fix \(i\ne0\), put \(\eta=\eta_{i0}\), and use \(\rho_*\) from (5).
Write \(h=|F|=p^q c,\ k_0=|K|=q^p\). We obtain
\[
 \begin{aligned}
 \sum_{x\in F^\#}L(\rho_*(x)) &\ge f(h-f),\\
 \sum_{x\in F^\#}L(\eta(x)) &\ge h-1,\\
 \sum_{x\in K^\#}L(\eta(x)) &\ge v(k_0-v).
 \end{aligned}                                                        \tag{7}
\]
For the first bound, the restriction coefficients of \(\rho_*\) at
\(\lambda,\bar\lambda\) differ by \(\pm1\) by the antisymmetric
identity and adjointness. Both orbits have size \(f\). The second
bound follows from (3) with \(j=0\) and one trivial, one nontrivial
index. For the third use the reciprocal of (3) on the two extensions
of \(\alpha_i,\alpha_{-i}\) to \(K\). Their multiplicities differ by
1 modulo \(p\), and both orbits have size \(v\).

Outside \(\mathcal F\), at least one of \(\rho_*(x),\eta(x)\) is
nonzero. On \(\mathcal W\) this follows from (2). Elsewhere, if
\(\eta(x)=0\), every \(\eta_{i'0}(x)\) with \(i'\ne0\) vanishes by
the power action. Summing (2) in the form supplied by
\(X_{i'k}(x)=0\) gives
\[
                    \sum_{i'}\eta_{i'k}(x)=1+q(\eta_{0k}(x)-1).
\]
This is nonzero since \(1-1/q\) is not in \(\mathbb Z[\zeta_{4g}]\).
For instance rational elements of that ring are integers by the
power basis. Equation (5), whose left side vanishes here, now gives
\(\rho_*(x)\ne0\). Lemma 2.1 therefore bounds the sum of the two
rational squared norms from below by 1 outside \(\mathcal F\).

## 7. Averaging

Set \(s_0=|S|=hf,\ t_0=|T|=k_0 v p\). Both global signed characters
have norm squared 1. Count the identity separately, where their two
squared degrees sum to at least 2. There are \(g/s_0\) translates
of \(F^\#\) and \(g/t_0\) translates of \(K^\#\), all disjoint.
Using (7) on them and the preceding pointwise estimate elsewhere
gives
\[
 \begin{aligned}
 2g\ \ge{}&2+\frac g{s_0}\bigl(f(h-f)+h-1\bigr)
              +\frac g{t_0}v(k_0-v)\\
          &+g-1-\frac g{s_0}(h-1)-\frac g{t_0}(k_0-1).
 \end{aligned}
\]
It follows that
\[
 \frac{qu}{p^q c}=\frac fh
 \ \ge\ \frac1g+\frac{v(k_0-v)-(k_0-1)}{k_0 v p}
 \ >\ \frac1p\,\frac{q-2}{q-1}(1-q^{1-p}),
\]
where the last equality of the fraction with the rightmost term
uses \(v=(k_0-1)/(q-1)\). This proves (1). \(\square\)

## 8. Arithmetic and exact use

The calculation only uses the two given elementary cores and their
abelian extensions \(F,K\), together with perfectness and odd order.
The integral coefficients in Sections 4–6 are obtained as finite
inner products of the ordinary lists. The Gram and support arguments
need no quantified map between unbounded spaces of class functions.
Each array uses at most \(pq\le g\) entries. The row and column
permutations are obtained by bounded search over powers modulo \(4g\).
The trace forms have dimension at most \(4g\). Computing a rational
orthogonal basis and a determinant by elimination takes a number of
pivot steps bounded by the matrix size. The product argument of
Lemma 2.1 has at most that many replacements. Signed coefficient
lists, conjugacy orbits, matrices and rationals are all primitive
recursive finite data. The existential invariant for any traversal
asserts the existence of the checked partial list and its computation
trace, as in the arithmetic manuscript.

The pinned source [TypePActionKernelRatio](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypePActionKernelRatio.lean)
also uses two disjoint saturations and an averaging inequality. At
the paired interface this proof replaces its character-family input
by (5) and the three bounds (7). This is a result under **reciprocal**
elementary core hypotheses. It does not assert the source ratio for
an isolated group lacking a partner.

Combining this theorem with [paired-field.md](paired-field.md) gives
the following conclusion for \(q<p\). No \(y\in Q\) can make
\(t=y^{-1}sy\) normalize \(U\) and act freely on \(U^\#\) when
\(1\ne s\in A\). In particular, in the source supporting setup,
\(U\) cannot be characteristic in the supporting Hall core.
The [ordered-pair theorem](ordered-pair.md) now derives the
supporting alternatives and excludes them under the specified
local normalizer hypotheses. The passage to elementary cores
is described in [the configuration theorem](configuration.md).
