# Orders of the two inner groups

The notation and the entry hypotheses are those of [the elementary pair theorem](Exclusion.md). We work first with either orientation. Thus
\[
 S=P\rtimes(U\rtimes B),\quad |P|=p^q,\quad |B|=q,\quad
 C=C_U(P),\quad D=U/C,\quad c=|C|,\quad u=|D|.
\]
On the other side \(T=Q\rtimes(V\rtimes A)\), use \(C'=C_V(Q),\ D'=V/C',\ c'=|C'|,\ v=|D'|\). In particular \(u\) and \(v\) count the **images**. They need not initially be the orders of the two groups \(U,V\). Write \(F=P\times C,\ K=Q\times C'\). These are normal abelian subgroups of \(S,T\) respectively.

## 1. The action and the witness test

For \(1\ne b\in B\) the endomorphism \(z\mapsto z^{-1}z^b\) is a bijection of \(U\) and of \(C\), hence also of \(D\). Thus \(B\) acts freely on both \(C^\#\) and \(D^\#\), with \([D,B]=D\). In particular \(q\) divides both \(u-1\) and \(c-1\). All these group orders are odd. We use \(X^\#=X\setminus\{1\}\) and \(X^b=b^{-1}Xb\).

Decompose the \(\mathbb F_pD\)-module \(P\) into simple summands by averaging projections, using \(p\nmid |D|\). Group isomorphic summands together. The sum of all summands of one type is intrinsic, since the projection from a simple submodule onto a nonisomorphic simple summand is zero. The group \(B\) permutes these components transitively, by irreducibility for the combined action. There are \(q\) components or one.

* With \(q\) components, all have dimension 1. The product of the coordinate weights is a \(B\)-invariant homomorphism on \(D\), hence trivial. Each coordinate is a square by odd order. The first \(q-1\) determine the last and give an embedding. Thus \(u\mid ((p-1)/2)^{q-1}\).
* With one component, the simple summand dimension divides \(q\). Dimension 1 would make \(D\) a group of scalars, centralizing \(B\), impossible since \(D\ne1\). Hence \(D\) acts irreducibly. Its commutative algebra in \(\operatorname{End}_{\mathbb F_p}(P)\) is a field, since any nonzero member has invariant kernel and therefore is invertible, and powers of an invertible matrix give its inverse in the algebra. Evaluation at any nonzero vector is injective and its image is \(D\)-invariant, hence surjective. This identifies \(P\) with the additive group of the field of size \(p^q\). Regard the **right** action \(z^d=d^{-1}zd\) as multiplication by the corresponding scalar. This is a homomorphism on the abelian \(D\). No nonidentity member belongs to \(\mathbb F_p^\times\) by freeness of \(B\) on \(D^\#\). As \(d^m\) is a prime-field scalar for \(m=(p^q-1)/(p-1)\), we get \(d^m=1\) and \(u\mid m\).

A witness is a linear character \(\lambda\) of \(F\), nonprincipal on \(P\), whose induction to \(S\) is irreducible. Restriction and adjointness give
\[
 \|\operatorname{Ind}_F^S\lambda\|^2
       =|\operatorname{Stab}_{S/F}(\lambda)|.
\]
Thus the test is a trivial stabilizer in \(D\rtimes B\). If \(\lambda\) is principal on \(P\), the induced character is constant at its degree there. If \(\lambda\) is nonprincipal on \(P\), all the terms of its induced restriction sum to zero over \(P\). This proves the exact nonconstancy test in [the source ratio](https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/KappaCandidateStatements.lean#L338-L352) when \(F\) is identified with the Fitting subgroup as in that application.

There are at least \((p-1)^q\) characters of \(P\) with trivial \(D\)-stabilizer in the first case, using all nonzero coordinates on the dual space. In the second case all \(p^q-1\) nonprincipal characters qualify because \(d-1\) is invertible for \(d\ne1\). A nonprincipal character of \(C\), when \(c>1\), combined with any of these gives a witness. Indeed it has trivial \(B\)-stabilizer since \(b-1\) maps \(C\) onto \(C\) in additive notation, and \(D\) acts trivially on \(C\).

If \(c=1\), any nontrivial stabilizer of the chosen characters injects into \(B\) and so is conjugate to \(B\). There are at most \(u\) conjugates. Each fixes \(p-1\) nonzero functionals by \(|C_P(B)|=p\) and equality of matrix and transpose ranks. In the split case \(u(p-1)<(p-1)^q\) gives a witness. In the field case absence of a witness requires \(u(p-1)\ge p^q-1\). Thus
\[
       \text{no witness}\quad\Longrightarrow\quad
                      c=1,\quad u=m,\quad\text{field action}.       \tag{6}
\]
These deductions work with either ordering of the distinct odd primes.

## 2. Numerical list

Now fix \(q<p\), and write \(n=(q^p-1)/(q-1)\). The only character input here, proved in [Characters.md](Characters.md), is
\[
 \text{a witness on the }S\text{ side}\quad\Longrightarrow\quad
 \frac{u}{c}>\theta\frac{p^{q-1}}q,\qquad
 \theta=\frac{q-2}{q-1}(1-q^{1-p}),                                 \tag{7}
\]
together with its reciprocal. Neither inequality is being assumed in an orientation lacking a witness.

**The \(T\) side.** We always have \(c'=1,\ v=n\), and a field action. If there is no witness use (6). Otherwise the reciprocal factor \(\theta'=(p-2)(1-p^{1-q})/(p-1)\) is \(18/25\) at \(p=5,q=3\) and is at least \(40/49\) for \(p\ge7\). A split action would give \(\theta'<p/2^{p-1}\le5/16\), impossible. In the field case
\[
        c'(n/v)<\frac{pq}{(q-1)\theta'}<2p+1.
\]
For \(p=5\) the middle expression is \(125/12\), and for \(p\ge7\) it is at most \(147p/80\). Every prime \(r\mid n\) satisfies \(r\equiv1\bmod 2p\). Indeed the order of \(q\) modulo \(r\) is \(p\) unless \(r\mid q-1\), in which case \(r\mid p\) by the geometric sum, impossible. Also \(c'\equiv1\bmod 2p\) by freeness. Both factors on the left are therefore 1.

**The \(S\) side.** The complete list needed is

| Action | Parameters | \(c\) | \(u\) |
| --- | --- | ---: | ---: |
| Full scalar group of norm one | \(p\not\equiv1\bmod q\) | 1 | \(m\) |
| Scalar subgroup of index \(q\) in the group of norm one | \(p\equiv1\bmod q\) | 1 | \(m/q\) |
| All diagonal squares of determinant 1 on three lines cycled by \(B\) | \(q=3,\ p\equiv11\bmod12\) | 1 | \(((p-1)/2)^2\) |
| Field action of the quotient | \(p=5,\ q=3\) | 7 | 31 |

For \(q\ge5\), \(\theta>2/3\), ruling out a split action because \(q/2^{q-1}\le5/16\). For \(q=3\), \(\theta\ge40/81\). A split action gives
\[
              u/c>40p^2/243,\qquad u\mid ((p-1)/2)^2.
\]
Since twice the lower bound exceeds \(((p-1)/2)^2\), \(c=1\) and the divisibility is equality. The full diagonal group follows by counting, and \((p-1)/2\) is odd and prime to 3, giving \(p\equiv11\bmod12\).

For a field action put \(d=m/u\). If a witness exists, (7) gives
\[
                         cd<\frac{q p}{(p-1)\theta}.
\]
The same conclusion follows from (6) otherwise. As on the \(T\) side, each prime dividing \(m\) is either \(q\) or \(1\bmod 2q\), and \(c\equiv1\bmod 2q\). For \(q\ge5\) the upper bound is at most \(7q/4\), giving \(c=1,\ d\in\{1,q\}\). For \(q=3,\ p\ge11\) it is less than 7, with the same consequence. For \((p,q)=(7,3)\) it is less than 8 and \(m=57,\ 3\nmid u\), giving \(d=3,\ c=1\). For \((p,q)=(5,3)\) it is less than 8 and \(m=31\), giving \(d=1,\ c=1\) or 7. Finally \(q\mid m\) exactly when \(p\equiv1\bmod q\), by reduction of the geometric sum modulo \(q\). Since \(q\nmid u\) this decides \(d\).

## 3. The comparisons used later

We shall use
\[
 \begin{gathered}
 k=(u-1)/q,\qquad k-1\ge(p+3)/2,\qquad u>p,\quad u>2q,\\
 v>2p q^2,\qquad qv>pu,\qquad v>4p^2,\qquad
 v>p^2q^2\quad\text{if }p\ge7.                                    \tag{8}
 \end{gathered}
\]
For \(q\ge5\), \(u\ge m/q\) gives \(k-1>p^{q-1}/q^2-2>p^2-2\). At \(q=3,\ p=5\), \(u=31\) gives \(k-1=9\). In the field case \(q=3,\ p\ge7\) we have \(k-1\ge(p^2+p-11)/9\ge(p+3)/2\), the last comparison reducing to \((2p+7)(p-7)\ge0\). In the split case \(p\ge11\) and \(k-1=(p-5)(p+3)/12\ge(p+3)/2\). These prove the first line.

At \(p=5\) use \(v=121\). For \(p\ge7\), \(3^{p-3}>p^2\) by induction, so \(v>q^{p-1}>q^2p^2\). Finally \(qv>q^p\) and \(pu<p^q p/(p-1)\), so compare \(q^p/p^q\) with \(p/(p-1)\). For fixed \(q\), \(q^j/j^q\) increases for \(j\ge q\) since \((1+1/j)^j<3\le q\). For the latter bound use the finite binomial expansion and \(i!\ge2^{i-1}\) for \(i\ge1\). At \(j=q+2\) the ratio is \(243/125\) for \(q=3\), and for \(q\ge5\) it exceeds \(q^2/9\) since \((1+2/q)^q\le(1+1/q)^{2q}<9\). Both lower bounds exceed \(p/(p-1)\).

## 4. Applying the group implication

If \(1\ne s\in A\) and \(y\in Q\), then \(t=y^{-1}sy\) cannot normalize \(U\) and act freely on \(U^\#\). Such an action would force \(|U|\equiv1\bmod p\). In the reduced scalar case \(q|U|=m\equiv1\bmod p\) contradicts \(1<q<p\). In the split case \(4|U|\equiv1\bmod p\) contradicts \(p>3\). In the exceptional case \(|U|=217\not\equiv1\bmod5\).

Only the full scalar case remains. As \(U\) is trivial on intersection with the prime-field units, cyclicity gives \(\gcd(m,p-1)=1\). Use the evaluation isomorphism of §1 with the vector \(s\), so \(s=P(1)\) in the additive field model and \(U\) is the full scalar group of order \(m\) acting by right conjugation. The group \(Q\) is abelian of order prime to \(p\) and is normalized by \(s\in A\le T\). The [group implication in Field.md, §3](Field.md) now contradicts \(q<p\). Once the list has been proved, these three congruences and the field implication suffice.

## 5. Bounds and scope

For the group table of size \(g\), submodules and summands are subgroups of \(P\), enumerable among \(2^g\) masks. Averaging projections uses at most \(g\) matrices per step and each direct decomposition adds at most \(q\) summands. Linear maps can be tabulated within \(p^{q^2}\) entries for the list of matrices. Subalgebras can be formed by bounded closure inside this list. Every strict closure step adds an entry. In the field case the resulting list itself has \(p^q\le g\) entries. Characters of an elementary abelian group are its dual vectors written using a primitive \(p\)-th root, and on \(C\) there is a nontrivial character if \(C\ne1\) by taking a prime-order quotient. All inequalities above are rational, with positive denominators. Induction for the numerical estimates uses bounded powers and integer comparisons. The finite choices can be made by taking the first entry of the corresponding checked list, or reasoned with by existential induction on a checked partial trace.

These arguments adapt [B1 ordered pair, §2](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/ordered-pair.md) and [B1 paired field, §§2–3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B1/paired-field.md). Here the calculation uses both orientations from the start. The character ratio in §2 will only be supplied for this paired setting. No conclusion about an isolated maximal subgroup is required.
