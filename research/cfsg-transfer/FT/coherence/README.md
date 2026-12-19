# Why the induced family cannot be coherent

**Paper result.** The contradiction below proves the character-theoretic part of [FPF_type_iii_v_induced_family_noncoherence][statement]. It works for all three local types III, IV and V on the same hypotheses. The passage from the named local types to those hypotheses is separate and is itemized in §§1 and 6. The argument uses ordinary integral virtual characters, plus exact cyclotomic comparisons. It requires neither real analysis nor an enumeration of proposed isometries.

## 1. Statement, domain and local inputs

Let \(G\) be a finite nonabelian simple group of odd order whose proper subgroups are solvable. Take a maximal subgroup \(M\) of type III, IV or V and **any** witnessed configuration \((M,U,W_1,W_2)\) as in the [source statement][statement]. Write
\[
 A=W_1,\quad B=W_2,\quad W=A\times B,\quad W^\circ=A^\# B^\#,\qquad
 e=|A|,\quad p=|B|,\quad K=M',\quad h=|K|,
\]
where \(X^\#=X\setminus\{1\}\). The following are the precise local inputs to the proof.

1. \(M=K\rtimes A\), \(A,B\) cyclic of coprime odd orders greater than one, \(p\) prime, \((e,h)=1\), and \(C_K(a)=B\le K'\) for every \(a\in A^\#\). The set \(W^\circ\) has trivial intersections outside \(W\). This means that any conjugator returning even one of its elements to the set lies in \(W\).
2. On \(S_M=K^\#\cup(W^\circ)^M\) we have [Dade data](dade.md) for \(M\), with the canonical signalizer of the source at each \(x\in K^\#\) and trivial normal factor on the mixed part. Superscript \(M\) on a set here denotes the union of its conjugates. Write \(\tau\) for the extension, \(\Delta\) for the union of the \(G\)-packets over \(K^\#\), and \(\mathcal W=(W^\circ)^G\).
3. There is a compatible type II partner, with **the same** \(A,B\) interchanged,
\[
 N=L\rtimes B,\qquad L=N'=H\rtimes E,\qquad H=\operatorname{hallCore}(N).
\]
Here \(E\ne1\), \(B\) normalizes \(E\), \((|L|,p)=1\), \(C_L(b)=A\) for every \(b\in B^\#\). The subgroup \(H\) contains \(A\), is normal in \(N\) and Hall in \(G\), and \(H^\#\) has trivial intersections outside \(N\).
4. Put \(X=\{x\in L^\#:C_H(x)\ne1\}\). In the case of nonfree \(E\)-action on \(H^\#\), use that \(X\) has trivial intersections outside \(N\) and \(X^G\cap\Delta=\varnothing\). The local character input for this case is the equal-degree pair specified in §4. It is only needed when \(\exists t\in E^\#, C_H(t)\ne1\).

The local analysis [§1](../local-analysis/README.md) gives these subgroup data, relative to the local lemmas listed there. In particular its type II witness satisfies the full-exponent free subgroup condition on \(E\) used to construct the equal-degree pair. In [ordinary characters, OC-13–15](../ordinary-characters/README.md), make the substitution
\[
 (M,K,U,A,B,e,b)_{\rm OC}=(N,L,E,B,A,p,e).
\]
The index \(j\ne0\) there is our \(i\ne0\) below. The mixed saturation is disjoint from \(\Delta\) by (1) of [the packet argument](dade.md). It is disjoint from \(L^G\) since \(p\nmid |L|\).

The exact domain in [the definitions][definitions] is the additive group
\[
 \Lambda=\operatorname{span}_{\mathbb Z}\{
     \operatorname{Ind}_K^M\theta:\theta\in\operatorname{Irr}(K),\ \theta\ne1_K\}.
\]
A candidate \(\nu\) is an additive map from \(\Lambda\) to the integral virtual characters of \(G\), preserving every inner product, with
\[
      \nu f=\tau f\qquad(f\in\Lambda,\ f(1)=0).
 \tag{1}
\]
Here \(\tau\) is [the given map][dadefn], which copies each value to its packet, extended by zero. Fusion in the Dade data makes any choices of representatives immaterial. Every \(f\in\Lambda\) vanishes off \(K\) by normality, so the right side of (1) has support in \(\Delta\). No values of \(\nu\) at characters outside the indicated lattice will be used.

For clarity, choose one \(\theta\) per \(A\)-orbit of nonprincipal irreducibles of \(K\). Their inductions are a basis of \(\Lambda\). Restriction back to \(K\) gives the orbit sum with multiplicity equal to the stabilizer order. By reciprocity distinct basis elements are orthogonal and their squared norms are those stabilizer orders. Thus the definition using a span of functions introduces no hidden choice of relations. Degree zero amounts to \(\sum_\theta a_\theta\theta(1)=0\) on the integer coordinates. There is a nonprincipal linear \(\gamma\) since \(K\ne1\) is solvable. Hence this kernel has basis
\[
 \operatorname{Ind}_K^M\theta-\theta(1)\zeta
 \quad(\theta\ne\gamma),\qquad \zeta=\operatorname{Ind}_K^M\gamma,
\]
after using \(\gamma\) as representative. This also proves that (1) is the exact finite lattice condition. What follows rules out **every** assignment of images satisfying it.

## 2. The signed array, including composite \(e\)

Let \(\alpha_i,\beta_j\) be the powers of generators of the character groups of \(A,B\), respectively. Indices 0 denote principal characters. Set
\[
     X_{ij}=\operatorname{Ind}_W^G((\alpha_i-1)(\beta_j-1)).
\]
There are orthonormal signed irreducibles \(\eta_{ij}\) indexed by all pairs, with \(\eta_{00}=1\), such that
\[
 X_{ij}=\eta_{ij}-\eta_{i0}-\eta_{0j}+1,\qquad
 \eta_{ij}(ab)=\alpha_i(a)\beta_j(b)\quad(ab\in W^\circ).
 \tag{2}
\]
Power changes on the field act by multiplication of the two indices. We give the details since primality of \(e\) is unavailable here. This transposes the earlier B1 fixed-row argument, §2, and uses the intersection argument of B1 paired characters, §4.

On functions supported in \(W^\circ\), induction preserves inner products and extends by conjugacy with zero elsewhere, by the returning-conjugator assertion. Thus for \(i,j,k,l\ne0\)
\[
 [X_{ij},1]=1,\qquad [X_{ij},X_{kl}]=(1+[i=k])(1+[j=l]).
\]
Each \(T_{ij}=X_{ij}-1\) is an integral vector of squared norm 3 on nonprincipal irreducibles. It consists of three signed units on distinct underlying irreducibles and has degree \(-1\).

Group the nonzero indices \(i\) by the exact order \(m\) of \(\alpha_i\). Within one block the power changes are transitive on cells, by coprimality of \(m,p\) and lifting units in the Chinese remainder theorem. Both dimensions \(\varphi(m),p-1\) are positive and even. No underlying unit has opposite signs in two triples of one block. Otherwise carry the first triple to the second by a power change. The second would have two entries of opposite signs and equal degree in absolute value. Their degrees cancel, leaving a nonprincipal signed unit of degree \(-1\), impossible since \(G\) is perfect.

Hence within a block the signed triples intersect in exactly one unit for distinct cells sharing a row or column, and are disjoint when both indices differ. In each cell the units shared along the row and those shared along the column are disjoint. The numbers of each are constant by transitivity, positive, and sum to at most three. Neither number can be two. Indeed in such a row or column the two-element sets of shared units would pairwise intersect in one, with each unit repeated somewhere. Starting with \(\{a,b\},\{a,c\}\), a family containing \(a\) throughout cannot repeat the other units. Otherwise \(\{b,c\}\) must occur and there can be no fourth member. The resulting length three is odd. Thus every row and column has one common signed unit and each cell has one private signed unit.

If \(e\) is composite, the block \(m=e\) has at least four rows. Triples in distinct blocks sharing a column have inner product one. They share precisely one underlying unit with the same sign. The only other possibility, three common units with one sign changed, contradicts equality of degrees. Every outside triple must meet each triple in the same column of the large block. Its three units cannot meet all those triples without their common column unit. Thus the column units agree across blocks. Row and private units avoid all column units by their construction within each block. Row units cannot recur across blocks since this would give a second intersection in some common column. Neither can a row unit be private in another block, for the same reason. Finally cells in different blocks and different columns can now share only a private unit, excluded by orthogonality. The case of prime \(e\) has just one block.

Call the common units \(-\eta_{i0},-\eta_{0j}\) and the private units \(\eta_{ij}\). This gives the first formula of (2), equivariantly under power changes since the intersections determine the labels. For the second, restrict \(\eta_{ij}\) to \(W\) and subtract \(\alpha_i\beta_j\). By the first formula and reciprocity its coefficient matrix \(c_{kl}\) satisfies \(c_{kl}-c_{k0}-c_{0l}+c_{00}=0\). A matrix of that form gives zero on \(W^\circ\) by summing a full set of characters on either cyclic factor. This proves (2). The same argument shows that irreducibles outside the array vanish on \(W^\circ\).

Write \(C_j=\sum_i\eta_{ij}\), \(R_i=\sum_j\eta_{ij}\). For any virtual character \(T\) vanishing on \(\mathcal W\), set \(t_{ij}=[T,\eta_{ij}]\). Orthogonality to \(X_{ij}\) gives
\[
                  t_{ij}=t_{i0}+t_{0j}-t_{00}.                    \tag{3}
\]
If \(t_{00}=0\) and some \(t_{i0}\ne0\), every column contains a nonzero entry. The array costs at least \(p\) in squared norm. Equality forces exactly \(\pm R_i\) on the array. In fact column 0 then has just one entry \(\pm1\), and a nonzero \(t_{0j}\) would give \(e-1\ge2\) nonzero entries in its column. The reciprocal assertion with rows and columns exchanged also holds. In particular any nonzero array contribution with \(t_{00}=0\) costs at least \(\min(e,p)>2\).

## 3. What coherence forces on \(M\)

Use the [three-character calculation, §§1–3](../alternative-proof/three-characters.md) with the array (2) and [Dade integrality and the isometry](dade.md). We spell out the inputs and the particular output used here. The free action on \(K/K'\setminus\{1\}\) follows from \(C_K(a)=B\le K'\) by coprime lifting. Hence \(\gamma\) has free orbit and \(\zeta\) is irreducible of degree \(e\). For one \(j\ne0\), that calculation constructs a signed irreducible \(\psi_j\) with \(\psi_j(ab)=\beta_j(b)\) for \(a\in A^\#\), \(b\in B\). Its restriction \(\theta_j\) to \(K\) is a signed irreducible of degree \(D=1+ek\), with \(k\) even and \(|D|>1\). Put \(\mu_j=\operatorname{Ind}_K^M\theta_j\) and \(P=\operatorname{Ind}_K^M1_K\). Then
\[
 \chi=\nu\zeta,\quad
 \nu\bar\zeta=\bar\chi,\quad \nu\mu_j=C_j,\quad
 \tau(\zeta-P)=\chi-C_0 .
 \tag{4}
\]
Here \(\chi\) is a signed nonprincipal irreducible outside the array and \(\chi\ne\bar\chi\). In particular
\[
    \operatorname{supp}(\chi-\bar\chi),\
    \operatorname{supp}(C_j-D\chi)\ \subseteq\ \Delta.
 \tag{5}
\]
The first inclusion uses \(\zeta-\bar\zeta\) in (1), and the second uses \(\mu_j-D\zeta\). Only the extension \(\tau\) is applied to \(\zeta-P\). The degree-zero condition does not authorize applying \(\nu\) to \(P\).

For orientation, the divisibility in the cited proof comes from extending the local virtual character \(\psi_j-1-kP\). Its \(K^\#\)-part gives \(\tau(\mu_j-DP)/e\) and its mixed part gives \(\eta_{0j}-1-(C_j-C_0)/e\) by (2). Integrality gives a congruence modulo \(e\) on the ordinary character list. The norm \(2e\) of the difference with the conjugate forces equality of the two column differences. The subsequent parity step in that proof determines the principal column. This step is necessary for the free-partner bound below.

## 4. The opposite column when the action is not free

Suppose \(C_H(t)\ne1\) for some \(t\in E^\#\). The [local ordinary character calculation](../ordinary-characters/README.md) gives the following data on \(N\), where \(B\) is the outer factor. For an \(i\ne0\), there is a signed irreducible \(\psi\) with \(\psi(ab)=\alpha_i(a)\) on \(AB^\#\) and signed irreducible restriction to \(L\). Its sign is denoted by \(\delta\). Write
\[
  \pi_i=\sum_{j=0}^{p-1}\beta_j\psi,\qquad
  \pi_{-i}=\overline{\pi_i},\qquad \Phi_{\pm i}=\delta\pi_{\pm i}.
\]
The characters \(\beta_j\) are inflated from \(N/L\). There is an irreducible \(\xi\) induced from \(L\), of the same degree as \(\Phi_i\). The irreducibles underlying \(\psi|_L\) and the inducing character for \(\xi\) both detect \(H\), meaning that \(H\) is not contained in their kernels.

For precision, OC-14 produces an invariant irreducible and a free-orbit irreducible of \(L\) of equal degree, both detecting \(H\). OC-09 identifies the first with the restriction of the chosen row, and OC-15 proves \(\delta=1\) and gives \(\xi\) by inducing the second. We keep \(\delta\) in the calculation to exhibit the role of the sign. The two lists of twists in \(\Phi_i,\Phi_{-i}\) are disjoint, each with \(p\) distinct entries. This follows from the displayed values on \(AB^\#\), since \(i\ne-i\) and \(p>1\). Neither list contains \(\xi\) or \(\bar\xi\), which vanish outside \(L\). The latter two are distinct since in odd order only the principal irreducible is self-dual. Indeed inversion on classes fixes just the identity class, since a nonidentity element cannot be conjugate to its inverse by an element of odd order. The trace of this operator in the character basis counts self-dual irreducibles.

Every one of \(\Phi_i,\Phi_{-i},\xi,\bar\xi\) vanishes outside \(X\cup\{1\}\). They vanish off \(L\) by induction or the full sum of twists. For \(x\in L^\#\) with \(C_H(x)=1\), the \(H\)-conjugates of \(x\) fill \(xH\). An irreducible detecting the normal subgroup \(H\) has zero average on the coset, by projecting onto its \(H\)-fixed vectors. For \(\xi\), its restriction is the sum of conjugates of its inducing character, still detecting \(H\) by normality. This proves the vanishing and also proves it separately for \(\psi(x)\) and \(\bar\psi(x)\) there.

Let \(I=\operatorname{Ind}_N^G\). On class functions supported in \(X\) it preserves inner products, principal coefficients and conjugation, with support of the images in \(X^G\). These facts follow by the returning-conjugator assumption. We claim
\[
                   I(\pi_i-\pi_{-i})=R_i-R_{-i}.                   \tag{6}
\]
Put \(b_j=\beta_j(\psi-\bar\psi)\). The difference \(b_j-b_0\) vanishes on \(L\). Each element outside \(L\) is \(N\)-conjugate into \(AB^\#\) by coprime conjugation of its \(B\)-part and \(C_L(b)=A\). On \(ab\) there the difference has value
\((\beta_j(b)-1)(\alpha_i(a)-\alpha_{-i}(a))\). Hence (2), trivial intersections on \(W^\circ\) and transitivity of induction give
\[
 I(b_j-b_0)=X_{ij}-X_{-i,j}.
\]
Summing over \(j\), the result is the congruence
\[
              I(\pi_i-\pi_{-i})\equiv R_i-R_{-i}\pmod p
\]
in the integral virtual character lattice. Indeed the omitted terms are \(pI(b_0)\) and a multiple of \(p(\eta_{i0}-\eta_{-i,0})\). The left side has squared norm \(2p\) by isometry on \(X\), since the local difference is zero at 1. Each of the \(2p\) indicated entries costs at least one, with the prescribed sign the unique least-cost representative since \(p\ge3\). This proves (6). No divisibility of a degree correction by an irreducible degree is needed.

Now \(I(\xi-\bar\xi)=\lambda-\bar\lambda\) for an irreducible \(\lambda\ne1\). Indeed this is an anti-invariant integral vector of squared norm two. The pair \(\lambda,\bar\lambda\) lies outside the array by (3) and vanishing on \(\mathcal W\). Consider
\[
                       T_\pm=I(\Phi_{\pm i}-\xi).
\]
Both have zero principal coefficient and squared norm \(p+1\). Both have inner product \(-1\) with \(\lambda-\bar\lambda\). The difference of their coefficients at \(\eta_{i0}\) equals \(\delta\) by (6). Thus for one choice the coefficient at \(\eta_{i0}\) is nonzero. By (3) the array costs at least \(p\) and the separate pair costs at least one. Equality forces
\[
        T_\pm=\epsilon R_i+\epsilon'\lambda_*,
        \qquad \epsilon,\epsilon'\in\{1,-1\},\quad
        \lambda_*\in\{\lambda,\bar\lambda\}.
 \tag{7}
\]
This proves the required opposite column directly from the equal-degree pair.

Now \(C_j-D\chi\) and (7) have disjoint supports by (5). Taking the inner product and using the single common cell \((i,j)\) gives
\[
              0=\epsilon-D[\chi,T_\pm].
\]
This is impossible since the bracket is an integer and \(|D|>1\). It proves that coherence forces \(C_H(t)=1\) for every \(t\in E^\#\). Equivalently, one can observe directly that the underlying pairs of \(\chi\) and \(\lambda\) are disjoint by the orthogonality of their respective differences with their conjugates.

## 5. The free partner

Apply [the free-partner count](../FrobeniusPartner.md). For completeness the entire remaining inequality uses one additional member of \(\Lambda\),
\[
  R=\operatorname{Ind}_K^M(\operatorname{reg}_K-1_K),\qquad
  \|R\|^2=e(h-1).
\]
The degree-zero relation \(R-(h-1)\zeta\) and (4) give \(\nu R=(h-1)C_0\) off \(\Delta\). At \(g\) of order prime to \(e\), \(C_0(g)\) is an odd integer. Indeed the power action fixes the sum, and for each individual summand the action on its index can be realized by a power fixing \(g\), by the Chinese remainder theorem. Thus the individual values are rational cyclotomic integers and the nonprincipal indices pair with their negatives. The norm of \(\nu R\) bounds the proportion of elements off \(\Delta\) of order prime to \(e\) by \(e/(h-1)\). The positive rational trace form on the cyclotomic field justifies this restriction of the norm.

Put \(u=|E|\). We have \(h\ge p(2e+1)\) by the free action on \((K/K')^\#\) and \(B\le K'\), and \(u\ge2p+1\ge7\) by \(C_E(b)=1\) for \(b\in B^\#\). Every element of order meeting the primes of \(e\) is conjugate into \(H^\#\) or \(W^\circ\). In fact a prime-order power can be conjugated into \(H^\#\) since \(A\le H\) and \(H\) is Hall in \(G\). Its centralizer lies in \(N\) by trivial intersections. Each coset of \(H\) represented by \(t\in E^\#\) is a single \(H\)-orbit by the forced freeness, excluding \(L\setminus H\) from consideration. Outside \(L\), conjugate the \(B\)-part into \(B^\#\) as in §4, leaving a commuting \(A\)-part which must be nontrivial. Counting the two unions and using \(|\Delta|/|G|=(h-1)/(he)\) gives a lower bound strictly greater than
\[
       1-\frac1e-\frac1{up}-\frac{(e-1)(p-1)}{ep}
       =\frac{1-1/e-1/u}{p}\ \ge\ \frac{11}{21p}.
\]
The upper bound \(e/(h-1)<1/(2p)\) contradicts this. Hence on the four local inputs of §1 there is no coherent map (1).

## 6. Dependencies, arithmetic and exact uses

The target at [lines 573–578][statement] quantifies over all witnesses on each such maximal. The argument fixes an arbitrary witness, uses the matching partner with those cyclic factors, and never changes the prescribed local map. It proves the negation of the exact source existence assertion under the stated inputs. Replacing the matching partner by one unrelated to the witness, or replacing the canonical signalizers by a different isometry, would leave a gap.

| Required implication | Mathematical argument and remaining responsibility |
| --- | --- |
| A witnessed III, IV or V maximal supplies §1.1–3, and the disjointness and trivial intersections in §1.4 | [Local analysis](../local-analysis/README.md). This includes witness alignment, the prime \(p\), full cross-coprimality in the extended Dade data and Hall status in \(G\) on the opposite side. These are group-theoretic premises of this note. |
| The prescribed packet extension is an integral isometry with the stated means | [Dade map §§1–3](dade.md), from the exact local data using Sylow conjugacy. |
| Existence and arithmetic of the ordinary lists, and the equal-degree pair in §4 | [Ordinary characters](../ordinary-characters/README.md), with [character foundations](../ordinary-characters/foundations.md). The equal-degree pair must detect \(H\). |
| Coherence forces (4) and (5) | [Three characters §§1–3](../alternative-proof/three-characters.md) applied to §2. The three local labels use one calculation. |
| Nonfree and free action | §4 gives the nonfree contradiction and §5 the free contradiction. They cover every possible action of \(E\) on \(H^\#\). The only size distinction for constructing the global array is prime versus composite \(e\) in §2. |

Thus this note has no additional open isometry, orientation or norm assumption. The group-theoretic and ordinary-character premises just listed must be checked in their respective papers before the assembly can be called unconditional. The argument proves the requested noncoherence conclusion and does not require the full universally indexed conclusion about arbitrary auxiliary arrays in [the nearby statements][nearby]. Sections 2–4 construct and use a single array on the specified cyclic subgroups.

At most \(|G|\) ordinary coordinates occur per vector, and \(|A||B|\le |G|\) cells in (2). A candidate generator image has integral coordinates with sum of squares at most \(e\), so even the quantifier over maps in §1 reduces to lists of bounded integer coordinates. Integer matrices, signed units, rational cyclotomic coordinates and their power changes are finite data. The degree-zero basis test, orbit searches, signs and support masks are bounded once the tables are fixed. The induction invariant for any successive traversal is the existence of the checked prefix with its arithmetic traces. Each check is bounded after the witnesses for the primitive recursive table operations are recorded. Formula (4) in [the Dade argument](dade.md) uses at most \(2^{|G|}\) masks. The elementary conjugation inductions take place among subquotients of a fixed finite table, or by the least failing subquotient as in [the free-partner proof §5](../FrobeniusPartner.md). This accounts for the use of \(I\Sigma_1\) in the character contradiction, relative to the finite ordinary list construction. The argument refutes the isometry by identities forced on its generators, independently of the bounded search description.

The [Axiom assembly][assembly] uses this result at lines 651, 662 and 668 for the second derived Fitting assertion, exclusion of a supporting maximum, and prime factors. Later appearances at lines 676, 762 and 779 use the same universally quantified conclusion. The source [crossed-column proof][column] derives a four-member coherence result before producing the opposite column. Equation (6) replaces that intermediate theory in the present application. The earlier B1 fixed-row proof obtains a related row identity without assuming coherence in a more restrictive local situation. Its array proof transfers directly. Its later central-subgroup argument requires additional nilpotence and intersection assumptions, which have not been used for \(K\) here.

[statement]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L573-L578
[definitions]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L113-L160
[dadefn]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/OrientedSeparationFullCoreDadeSupports.lean
[nearby]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Statements/TypeIIIIVExclusionStatements.lean#L511-L569
[assembly]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/OddOrder/OddOrderTheoremUnconditional.lean#L640-L679
[column]: https://github.com/AxiomMath/CFSG/blob/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/FeitThompson/Representations/TypeIINonfrobeniusCrossedColumnData.lean
