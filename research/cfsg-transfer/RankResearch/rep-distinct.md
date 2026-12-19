# Semidihedral odd cores with different fixed subgroups

This argument addresses condition (C) of [the semidihedral reduction](lowrank-index.md) by restricting a faithful ordinary representation. The field automorphism factor is assumed trivial in this note. No assumption is imposed on the primes, nilpotence or Sylow subgroups of the odd core. The proof handles $q=7,9$ as well as larger parameters under its stated hypotheses.

## 1. Input and conclusion

Let $G$ be nonabelian simple with semidihedral Sylow 2-subgroups. Use the [involution fusion](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/fusion.md), [centralizer](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/centralizer.md), [local character table](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-local.md), [signed global columns](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-columns.md) and [even-element evaluation](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-twist.md) of the low-rank argument. The following list specifies the needed conclusions of those inputs.

* $E$ is a four-group with $N_G(E)$ inducing $S_3$. Write $E^\#=\{i,j,l\}$, $l=ij$. Denote the involution centralizers by $H_i$, their normal odd cores by $O_i$, and put $K=O_{2'}(C_G(E))$, $A_i=C_{O_i}(E)=O_i\cap K$. We have $C_G(E)=E\times K$.
* The common parameter is $q=p^f\ge7$ with $p$ odd. Write $h=\delta q\equiv-1\bmod4$ with $\delta=\pm1$, $k=(q-\delta)/2$ and $m=(q+\delta)_2$. In this note $H_i/O_i=Y=L\rtimes\langle v\rangle$ with $L=\mathrm{SL}_2(q)$, center $\langle z\rangle$ and quotient by the center $\mathrm{PGL}_2(q)$. The images of $i,j$ are $z,v$. The image of $EK$ is the torus preimage $U=E\times T$ with $T=K/A_i$ cyclic of odd order $k$. Its projective torus has order $q-\delta$. A swap $w_i$ in $H_i$ normalizing $E$ interchanges $j,l$ and inverts $T$. These assertions follow already by lifting the torus and the swap over the odd kernel. In particular the preliminary description (2) of [the layer note](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-layer.md) uses no normal-component hypothesis.
* Set $e=[O_i:A_i]$, $r=[G:H_i]$. The signed irreducibles $\widehat B_0,\widehat B_1,\widehat P$ have degrees $X,X',X'+1$ where
\[
 X'=-q^2(X-1)/(X-q^2),\qquad
 r=e^2 h(h-1)(h+1)^2 X(X-1)/(X-h)^2 .
\]
Their absolute degrees exceed one. Also $q^2-X$ divides $q^2(q^2-1)$, $X-h\equiv 2m\bmod4m$, and their values on every element with involution power $i$ are those of $B_0,B_1,P$ on its image in $Y$. The corresponding statements hold with any member of $E^\#$ in place of $i$.
* We use the ordinary character and finite-field theory of [Volume I](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-transfer/OddOrder/03-characters.tex), its odd-order solvability theorem and, for one class-sum step, the ordinary integral projection argument of [sections](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sections.md) and [compatible selections](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/compatible.md).

Put
\[
 D_i=(K/A_i)^\vee\ \subseteq\ \operatorname{Irr}(K),\qquad
 b=[A_i:A_i\cap A_j],\qquad s=k/b.
\]
We use $D_i$ for a group of linear characters only in this note. The ratio $b$ is independent of the ordered pair by the $S_3$ action. It divides $k$ and $|D_i\cap D_j|=s$, since the intersection kills $A_i A_j$. Each $w_i$ inverts $D_i$ and exchanges the other two such groups. Inner conjugations by $K$ do not affect these characters.

**Theorem.** Under this input, if $b>1$ then $X=h^3$ and $L$ is contained in the image of $C_{H_i}(O_i)$ modulo $O_i$. In fact $O_i\le Z(H_i)$. The proof does not require the two-cover induction premise.

The case $b=1$ means precisely $A_i=A_j=A_l$. It is left separate. If in this case $A_i=1$, $j$ acts fixed-point-freely on $O_i$, hence inverts the abelian group $O_i$. This already gives (C). Indeed the action of $j$ on $O_i$ is then scalar inversion, and commutators with $j$ in $Y$ generate $L$ under conjugation by simplicity of $L/Z(L)$ and perfectness of $L$.

## 2. Odd cosets and the small representation

For the next steps abbreviate $O=O_i$, $A=A_i$, $H=H_i$. Every $j$-invariant irreducible $\lambda$ of $O$ has an extension to $O\langle j\rangle$, unique up to the sign on $j$. For each extension $\gamma$ the function $a\mapsto\gamma(ja)$ is an integral virtual character of $A$, being the difference of the two eigenspace characters. With the right sign it is a single irreducible $\alpha$ of $A$. This gives a bijection between the indicated $\lambda$ and all of $\operatorname{Irr}(A)$. Here $A$ can be nonabelian.

In detail, extension and the description of the remaining irreducibles are the cyclic quotient argument of [sections §3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sections.md). In the coset $jO$ the elements with involution power $j$ are precisely $jA$. The other fibers are its conjugates under $O$, since every involution over $jO$ is an $O$-conjugate of $j$. Each has the same size and the conjugations inside $jA$ are by $A$. Thus averaging a class function on the coset is equivalent to averaging on $jA$. The restrictions of one extension per invariant row are orthonormal on this coset, by subtracting the ordinary inner product on $O$ from twice that on $O\langle j\rangle$. All other rows there are zero or the negative choices of sign. They consequently span the coset class functions, proving the bijection by integral norm one. In particular
\[
 n_\lambda=\lambda(1)\ \text{is odd},\qquad n_\lambda\ge\alpha(1).
\]
The first assertion uses degree divisibility in $O$. The extension with $\gamma(ja)=\alpha(a)$ is called positive here. Conjugation by $K$ respects the correspondence. Conjugation by $w_i$ does also, regarding the action of $j$ on $O$ as unchanged by replacing $j$ with $ij$, since $i$ centralizes $O$.

Take a genuine irreducible $\chi=\epsilon\widehat B_t$ with $t=0$ or $1$ and sign $\epsilon$ chosen for positive degree $d$. We may take
\[
                            d<2q^2 .
\tag{1}
\]
Indeed if $|X|\ge2q^2$ the displayed formula for $X'$ gives $|X'|<2q^2$. The strict inequality also holds at the endpoints. By simplicity $\chi$ is faithful.

The $O$-isotypic space $V_\lambda$ of this representation has dimension $n_\lambda d_\lambda$ with $d_\lambda$ the multiplicity of $\lambda$. Since $\chi(io)=\epsilon h$ for all $o\in O$, the two $i$-eigenspaces in its multiplicity space have equal size whenever $\lambda\ne1$. For $j$-invariant $\lambda$, let $u_\lambda,u'_\lambda$ be the traces of $j,ij$ on the multiplicity space, using the positive extension for $j$ and the identity on its first tensor factor for $i$. Thus $j,ij$ act on $V_\lambda$ by the same extension operator on the first factor, tensored with the respective multiplicity operators. This follows from Schur's lemma and the commuting involutions. All other isotypic spaces occur in interchanged pairs when computing these traces.

By evaluation at the involution $j$,
\[
 \chi(jc)=\epsilon\left(1+2\delta\sum_{\theta\in D_j}\theta(c)\right)
                         \qquad(c\in K).
\tag{2}
\]
Indeed the values are $\epsilon h$ on $A_j$, and $\epsilon$ elsewhere, and $h-1=2\delta k$. Write $\mathcal A=D_j|_A$, a cyclic group of $b$ linear characters. The corresponding restriction from $D_l$ is $\mathcal A^{w_i}$. Comparing (2) on $A$ with the coset correspondence gives, for nonprincipal $\alpha$,
\[
 u_\lambda=2\epsilon\delta s\,[\alpha\in\mathcal A],\qquad
 u'_\lambda=2\epsilon\delta s\,[\alpha\in\mathcal A^{w_i}] .
\]
The traces on the two $i$-spaces are $(u_\lambda\pm u'_\lambda)/2$. Their dimensions are both $d_\lambda/2$, hence
\[
 d_\lambda\ge2s\bigl([\alpha\in\mathcal A]+
                                      [\alpha\in\mathcal A^{w_i}]\bigr).
\tag{3}
\]
Every $\lambda$ associated to a member of $\mathcal A$ is fixed by $K$, by the correspondence and invariance of the restriction of a linear character. Its inertia group modulo $O$ contains $U$. We call the members of $\mathcal A\setminus\{1\}$ the required labels.

The same facts for the traces at nonprincipal labels hold with the opposite sign when $\chi=\epsilon\widehat P$, since the formula inside parentheses in (2) is then $-2-2\delta\sum_{\theta\in D_j}\theta(c)$. The $i$-balance for nonprincipal $O$-spaces follows from $\chi(io)=-\epsilon(h+1)$ in that case.

## 3. Proper inertia groups

Here is the precise overgroup observation. A proper subgroup $I$ of $\mathrm{PGL}_2(q)$ containing the full projective torus of order $q-\delta$ is that torus, its normalizer, or in the split case a point stabilizer at one of its two eigenlines.

In the split case put the pair at $0,\infty$. If any image of the pair overlaps it in just one point, the two tori have that point in common. In coordinates sending it to infinity they consist of all homotheties at two distinct finite centers. Composing two with reciprocal multipliers distinct from one gives a nonzero translation. All translations follow by the multipliers. This is the whole point stabilizer, maximal by double transitivity. If every image is disjoint or equal and the pair moves, the disjoint images partition the projective line by transitivity of the torus off $0,\infty$. The other pairs must be $\{a,-a\}$ since the equivalent pairing of the regular multiplicative group commutes with multiplication and squares to the identity without fixed points. Thus a preserving map $(a x+b)/(c x+d)$ satisfies $bd-ac x^2=0$ except at most two nonzero $x$. At $q\ge7$ there are at least two remaining squares. This forces $bd=ac=0$, leaving only the normalizer, contrary to movement.

For the nonsplit case the torus acts regularly on the rational points. If its two eigenlines belong to distinct $I$-orbits, each such orbit contributes $|I|(1-1/(q+1))$ to the count of fixed points of nonidentity elements on the quadratic projective line. The rational points contribute $|I|-(q+1)$. Their sum is at most $2(|I|-1)$, forcing $|I|\le q+1$. If the eigenlines share an orbit the group contains their swap. The following gives the rest of the count as in [B3.23 §2](SemidihedralLocalPrimes.md). Write $uv$ for the rational point stabilizer order, with translation order $u$ and multiplier order $v$. Subtracting the contributions of the known two orbits from $2(|I|-1)-(q+1)(u-1)$ leaves $u(v-q-1)+2q\ge0$. For $u>1$, $v\le u-1$ gives $(u-2)(q-u)\le0$, hence $u=q$ since $u$ is odd. Full translations at two points generate the special projective group, and the torus contains a nonsquare determinant, contrary to properness. For $u=1$ the remainder $q+v-1>0$ is at least $|I|/2=(q+1)v/2$, so $v\le2$ and the order gives precisely the normalizer.

Apply this observation to the projective inertia group of a required label. It suffices to work projectively since the inertia group contains $i$. If it is the full group, use §4 instead. For torus or normalizer inertia, the orbit length is $q(q+\delta)$ or $q(q+\delta)/2$. For Borel inertia it is $q+1$ with $\delta=1$.

There are at most two positions in any such orbit fixed by $U$. For a Borel orbit they correspond to the two fixed points on the projective line. For torus or normalizer inertia the only cyclic subgroup of order $q-\delta$ inside the projective normalizer is the torus, as all outside elements square to the identity. Thus fixed cosets come from the normalizer itself. If there are two positions they are exchanged by $w_i$. Therefore (3) guarantees dimension at least
\[
                  2s n_\lambda [\mathrm{PGL}_2(q):I]
\tag{4}
\]
**per required label** in this orbit. In detail, if two required labels occur, (3) gives $4s$ at either one. If there is only one, $2s$ suffices. Multiplicities and ordinary degrees are unchanged along the orbit. Different orbits give disjoint subspaces. In particular the cost in (4) is at least $2s(q+\delta)n_\lambda$ and is at least $q/2$ times this for torus and normalizer inertia.

## 4. Invariant labels and the central extension

Suppose $\lambda$ is $H$-invariant and corresponds to a required label. It has an extension $\gamma$ to $H$ on which $i$ acts trivially and with $\gamma(ja)=\alpha(a)$ for $a\in A$.

To see this choose a matrix representation $\rho$ of $O$ for $\lambda$ of degree $n=n_\lambda$. Choose intertwiners $T_x$ implementing left conjugation by a representative $x$ of each coset of $O$, with $T_1=1$. Make $\det T_x=1$ by adjoining an $n$-th root of its inverse determinant. Extend the choice by $T_{o x}=\rho(o)T_x$. The discrepancies $T_x T_y T_{xy}^{-1}$ are scalars depending only on $xO,yO$. By determinants they are roots of unity of order dividing $n|O|$, odd by degree divisibility. Associativity of matrix products gives the factor-set identity. Taking pairs of a coset and a scalar in the group they generate, with multiplication using this discrepancy, gives an odd central extension of $Y$.

This central extension splits. In its preimage of $L$ take the last derived subgroup. It is perfect and maps onto $L$, with odd central kernel. The transfer and alternating form calculation of [sd-layer §1](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-layer.md) applies here to this extension, independently of (C). For clarity, each odd prime away from $p$ has cyclic Sylow subgroup in $L$, so transfer to its abelian preimage Sylow kills the central kernel at that prime. In the Sylow $p$-preimage of the translations the central kernel is in the derived group by transfer, hence equals the image of the alternating commutator pairing on $\mathbb F_q$. The pairing has exponent $p$ and is invariant by simultaneous square multipliers. A nonzero coordinate over $\mathbb F_p$ expanded in $x^{p^a} y^{p^b}$ with $0\le a<b<f$ would require $(q-1)/2\mid 1+p^{b-a}$. This leaves only $q=9$. There the nonsquare diagonal automorphism acts by $-1$ on the alternating plane through its determinant over $\mathbb F_3$, whereas the kernel is central in the extension of all of $Y$. Thus the kernel is trivial also at nine. The perfect subgroup just obtained is normal, and any involutory lift of $v$ completes it to a splitting, by orders. Such a lift exists by taking the 2-part in its coset. The splitting supplies scalar corrections making the $T_x$ an ordinary extension. As $i$ is central its scalar is $\pm1$. In fact its determinant is one because $i$ lies in the perfect residual of $H$ by the unique involution lift over $z$. Oddness of $n$ now gives scalar one. Twisting by the quotient sign gives the positive extension.

The function $c\mapsto\gamma(jc)$ on $K$ is a linear character $\beta$ extending $\alpha$. In fact it is a virtual character by the two eigenspaces of $j$. On each coset $jcO$ the mean of $|\gamma|^2$ is one. Indeed for the extension matrix $M$ at $jc$ the mean of $\operatorname{tr}(M\rho(o))\operatorname{tr}(\rho(o)^{-1}M^{-1})$ is $\operatorname{tr}(MM^{-1})/n=1$ by matrix orthogonality. In this coset all involution powers are over the image of $j$ because $c\in K$ has odd order. Those with involution power exactly $j$ are $jcA$, and the other fibers are conjugate under $O$. Thus averaging on $jcA$ gives the same result, and averaging these means over $K/A$ gives norm one on $K$. Its value at one is $\alpha(1)=1$, since every required label is linear. Also $\beta^{w_i}=\beta$ by $\gamma(i)=n$ and $j^{w_i}=ij$.

On $V_\lambda$ write the $H$-representation as the extension tensored with a representation of $Y$ of character $\nu$. This is possible by the intertwining property of the extension. For each $c\in K$ the trace on this space at $jc$ equals $\beta(c)\nu(v\bar c)$, with $\bar c$ the image in $T$. This equals the part of (2) formed from the characters of $K$ restricting to $\alpha$ on $A$. Here is a justification that rules out contributions from other isotypic spaces. Average $\chi(jca)$ over $a\in A$ against $\overline{\alpha(a)}$. The $\alpha$-projection in the $j$-coset formula on $A$ alone would not suffice for translated cosets. Instead average over **all** $o\in O$ against $\overline{\gamma(jco)}$. Matrix orthogonality suppresses every other $O$-type, including possible types interchanged by $jc$. The answer is $\nu(v\bar c)$. The integrand is a class function on that coset, so this is equally the average over $a\in A$ against $\overline{\beta(c)\alpha(a)}$ by the preceding fiber argument. Consequently
\[
 \nu(v\bar c)=2\epsilon\delta
       \sum_{\theta\in D_j,\ \theta|_A=\alpha}(\theta/\beta)(c)
\tag{5}
\]
for a $B$ row, and with the opposite sign for the $P$ row. All $s$ quotient characters in (5) are distinct and nonprincipal. Indeed $w_i$ fixes $\beta$ but cannot fix a nontrivial $\theta\in D_j$. If it did, $w_j$ would invert $\theta$, so the cube of the product of the two transpositions would invert the nontrivial odd-order character while acting trivially.

In the ordinary table of $Y$, only rows $P_\eta$ can contribute to a nonprincipal Fourier coefficient on $vT$. For an inverse pair $\psi,\psi^{-1}$ of nonprincipal characters of $T$, one such genuine row contributes a sign times
\[
                     \psi+\psi^{-1}
         \quad\text{or}\quad \psi-\psi^{-1}
\]
according as its central sign is positive or negative. The dimension is $q+\delta$. For $a$ of the two positions occupied in (5), namely $a=0,1,2$, their sum of coefficients has absolute value $2a$. Thus there must be at least $a$ genuine positive-central rows of this degree. Since $i$ acts trivially on the extension, balance gives an equal negative-central dimension in $\nu$. The total contribution from this required label is at least
\[
                             2s(q+\delta)n_\lambda .
\tag{6}
\]

## 5. The contribution over the principal character of $O$

Let $\nu$ now be the actual character on $V^O$, viewed on $Y$. Evaluation at $jc$ is given by just the part of (2) trivial on $A$. Evaluation at an element with involution power $z$ is exactly the local signed row, since every lift has the same involution power $i$ and the prescribed value on its whole coset of $O$. Denote $\dim V^O$ by $d_0$.

For $\epsilon\widehat B_t$ this gives
\[
 \nu(vt_0)=\epsilon\left(1+2\delta\sum_{\psi\in D_j\cap D_i}\psi(t_0)\right)
                 \quad(t_0\in T),\qquad
 \nu(z)=\epsilon h,\quad \nu(zu)=0,
\]
where $u$ is a nonidentity unipotent. For the $s-1$ nonprincipal positions the argument of (5) gives at least $s-1$ genuine positive-central $P$ rows. The constant coefficient of absolute value $|1+2\delta|$ requires at least that many $A$ or $B$ rows. The exceptional $P$ with trivial odd parameter has zero value at $vT$, since the two terms have opposite signs. In the negative sign $\delta=-1$, counting only these contributions and using $d_0=2\dim(V^O)_+-\nu(z)$ gives
\[
 d_0\ \ge\ 2(s-1)(q-1)+2+\epsilon q
       \ \ge\ 2s(q-1)-3q+4 .
\tag{7}
\]

For $\delta=1$ a more precise estimate will be useful. Let $a,c$ count the genuine $A,B$ rows in $\nu$, and $p_\pm,t_\pm$ the genuine $P,C$ rows according to their central signs. Count all multiplicities. Here $a+c\ge3$, $p_+\ge s-1$. The values at $zu,z$ give
\[
 a+p_+-p_--t_++t_-=0,\qquad
 a+qc+(q+1)(p_+-p_-)+(q-1)(t_+-t_-)=\epsilon q .
\]
Thus $2(t_+-t_-)=\epsilon+a-c$, and
\[
 \begin{aligned}
 d_0&=2(a+qc+(q+1)p_++(q-1)t_+)-\epsilon q\\
    &\ge 2(q+1)p_++(q+1)(a+c)-\epsilon\\
    &\ge 2s(q+1)+(q+1)-\epsilon .
 \end{aligned}
\tag{8}
\]

Later we use $\chi=-\widehat P$ for $\delta=-1$. Its formula at $vT$ has the $s-1$ nonprincipal entries with coefficient $-2$ and constant coefficient zero. Its trace at $z$ is $1-q$. Hence
\[
                    d_0\ge 2(s-1)(q-1)+(q-1).
\tag{9}
\]

## 6. Excluding nonlinear labels

Return to the choice of $B$ row with $d<2q^2$. The $\alpha\in\mathcal A$ corresponding to linear $\lambda$ form a subgroup. Indeed they are the restrictions of the $j$-invariant linear characters of $O$ that restrict into $\mathcal A$. On such linear characters the positive extension takes value one at $j$, so this assertion follows directly from the correspondence. A proper subgroup would miss at least $2b/3$ labels because $b$ is odd. At every missing label $n_\lambda\ge3$, by degree divisibility in $O$.

For each required label (4) and (6) give a contribution of at least $2s(q+\delta)n_\lambda$. Together with (7) or (8) this gives, if the subgroup is proper,
\[
 d\ge \tfrac73(q^2-1)+
 \begin{cases}
     q,&\delta=1,\\
     -3q+4,&\delta=-1 .
 \end{cases}
\]
Here $2sb(q+\delta)=q^2-1$ and the baseline includes the principal label. The right side exceeds $2q^2$. For $\delta=1$ use $q\ge7$. For $\delta=-1$ use $q\ge9$, so the difference is $(q^2-9q+5)/3>0$. This contradicts (1). Thus **all required labels come from linear characters of $O$**.

## 7. Linear characters with Borel inertia

For a label of this kind $\delta=1$. Label its orbit of $q+1$ distinct linear characters of $O$ by the projective points $x$, writing $\lambda_x$. The points fixed by $U$ are $0,\infty$, $j$ acts by $x\mapsto -x$ and $T$ by the odd subgroup of multipliers. The characters in the orbit have order dividing $b$. Indeed for a $j$-invariant linear character restriction to $A$ is injective on such characters by the coset correspondence, hence preserves order. We only use this at one endpoint and then conjugate.

**Claim.** For each nonzero finite $x$ the restriction $\lambda_x|_{K'}$ has stabilizer exactly $A$ in $K$.

We have $K'\le A$ by cyclicity of $K/A$. Invariance under $A$ follows by linearity on $O$. Suppose some $c\in K$ with nonidentity image $t\in T$ fixes this restriction. Using coordinates on labels compatible with conjugation, $\lambda_{tx}/\lambda_x$ is trivial on $K'$, hence its restriction to $A$ is invariant under every multiplier. We derive a contradiction which also covers the case that taking powers of the original orbit might collapse it to a constant orbit.

Let $D$ be the subgroup generated by all differences $\lambda_u/\lambda_v$. It is abelian of exponent $m_0>1$ dividing $b$. Choose a prime $\ell\mid m_0$ and raise differences to the power $m_0/\ell$. This is a nonzero equivariant quotient of the augmentation space of the permutation module on the $q+1$ points over $\mathbb F_\ell$, sending $e_u-e_v$ to the indicated power of the difference. Indeed this prescription respects all relations by expressing each difference relative to one fixed base point. Since $\ell\mid k$ we have $\ell\nmid q(q+1)$.

The augmentation space is simple for $\mathrm{PGL}_2(q)$ over $\mathbb F_\ell$. After extending the field to split the translation subgroup, each of its $q-1$ nonprincipal weights occurs once on the finite points. The full multiplier group is transitive on them by the fixed-point-free action on the additive group and its dual. If a submodule contains one of them, it contains their whole sum, precisely the span of differences between finite points. Conjugating gives every difference. Otherwise translations act trivially on it and so do all their conjugates. The special projective group they generate is transitive, and the constant vectors intersect the augmentation space trivially since $\ell\nmid q+1$. Thus the claimed equivariant quotient is injective.

For any character difference whose restriction to $A$ is invariant by $T$, multiply it by its $j$-conjugate. This product is $j$-invariant, and its restriction to $A$ is still invariant by $T$. Hence the product itself is invariant under $K$, by injectivity of restriction on $j$-invariant linear characters. Apply this to $\lambda_{tx}/\lambda_x$ and take the indicated power. The vector
\[
                  e_{tx}+e_{-tx}-e_x-e_{-x}
\]
would then be invariant by the odd multipliers. They act regularly on the $k$ unordered pairs $\{x,-x\}$ since $-1$ is a nonsquare. The two distinct pairs in this vector have opposite nonzero coefficients and $\ell$ is odd. This proves the claim.

Now consider the sum of all the interior positions of these linear Borel orbits in the representation of $G$, using each orbit just once. Every $K'$-weight there has $K$-stabilizer $A_i$. Conjugate by two elements of $N_G(E)$ sending $i$ respectively to $j$ and $l$. In the two new spaces the stabilizers are $A_j,A_l$ respectively. All three groups are distinct since $b>1$. These sums are direct by the distinct sets of $K'$-types. More importantly, neither new space intersects the **whole** sum of the one-dimensional $O_i$-types, including the principal type. Indeed any $K'$-type from a linear $O_i$-type is fixed by $A_i$ since $K'\le A_i$. Neither $A_j$ nor $A_l$ contains $A_i$ since they are distinct of the same order. This argument uses only the abelian images of $K'$ on these particular spaces.

Consequently for Borel orbits we may count the $q-1$ interior positions three times, and the two endpoints once. By (3)–(4) this improves the cost to
\[
                2s(3q-1)
          = 2s(q+1)\left(3-\frac4{q+1}\right)
\tag{10}
\]
per required label. For $\chi=\epsilon\widehat B_t$ under consideration, every other required position is now linear over $O_i$ by §6. Thus its own previously counted contribution remains disjoint from the two added copies.

## 8. All the forced linear characters are invariant

The required labels together with the principal one now correspond to a group of linear $O$-characters. The $H$-invariant ones form a subgroup. If it is proper, at least $2b/3$ of the labels have proper inertia. For $\delta=1$ the increase factor over $2s(q+1)$ for each of these labels is at least $5/2$ by (10) and the torus-normalizer bound $q/2$ in §3. Then
\[
 d\ge 2(q^2-1)+q>2q^2
\]
by (8). For $\delta=-1$ there is no Borel inertia, and the factor $q/2$ is at least three. Thus the bound of §6 again contradicts (1). All the required characters are $H$-invariant and linear.

Up to this point we have used neither the order equation for $r$ nor a projection outside the supplied ordinary columns. The argument permits unconstrained extra constituents of the small representation. We next determine its degree so that no such constituent survives.

## 9. Six linear characters without a normal component

Here we adapt [the six-character calculation](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-six.md). That note assumes (C), abelian $K$, a direct product with a torus inside $H$, and extensions of certain characters across the layer. We give the details replacing those hypotheses. We still have $\Gamma=1$ and $b>1$.

Choose $\theta\in D_i$ nontrivial on $A_j$. Then $\theta$ is also nontrivial on $A_l$ since $w_i$ inverts it and exchanges the latter two groups. Thus of $A_i,A_j,A_l$ only $A_i$ is killed. In the induced $S_3$ action on linear characters of $K$ its orbit $\Omega$ has size six. Indeed the only possible nonidentity stabilizer would be $w_i$, which inverts $\theta$. Divide the orbit into three pairs under $w_i$, with representatives $\theta_u$, $1\le u\le3$, one of them $\theta$ and the other two in $D_j$. Such a choice is possible since the four members killing $A_j$ or $A_l$ are exchanged between those two families by $w_i$. The three restrictions to $A_i$ are $1,\alpha,\bar\alpha$, with $\alpha\ne1$.

By §8 each of these restrictions comes from an invariant linear character of $O$, and by §4 each extends to a linear character $\gamma_u$ of $H$ trivial on $E$. The sign is chosen positive at $j$ and the principal character uses its trivial extension. Each $\beta_u=\theta_u/\gamma_u|_K$ lies in $D_i$, and is nonprincipal since $w_i$ fixes $\gamma_u|_K$ but fixes no member of the orbit. Define twelve signed irreducibles of $H$ by
\[
               R_{u,\mu}=\gamma_u P_{\mu\beta_u},
                  \qquad \mu\in\operatorname{Irr}(E).
\]
Here the second factor is inflated from the quotient, with the identification of $U=E\times T$ above. Its four labels for each $u$ are distinct even up to the swap since $\beta_u$ is nonprincipal of odd order. The three families have distinct restrictions to $O$ up to their common degree multiplier. All twelve signed degrees are $h+1$.

Take the central idempotent $f$ of $H$ that sums the twelve ordinary primitive idempotents. Its coefficient at $x$ is
\[
                    \frac{h+1}{|H|}\sum_{u,\mu}R_{u,\mu}(x^{-1}).
\]
At even-order elements this vanishes by the local table and summation over $\mu$. At odd-order elements the four terms for each $u$ agree. The coefficient is integral at two since $|H|_2=4m$ and $|h+1|_2=m$. On $c\in K$ its reduction at two is
\[
                          \sum_{\omega\in\Omega}\omega(c^{-1}).
\tag{11}
\]
Indeed $4(h+1)/|H|$ reduces to one. On the odd torus the row $P_{\mu\beta_u}$ is $\beta_u+\bar\beta_u$ with correction $(h-1)[t=1]$, which disappears on reduction. Multiplying by $\gamma_u|_K$ gives precisely the two members of the pair under $w_i$.

By (11) the reductions of the transported idempotents agree on odd elements centralizing two commuting involutions, by invariance under $N_G(E)$. This holds at every commuting pair by the fusion hypothesis. For two arbitrary involutions centralizing that odd element, conjugate inside its centralizer to put them in one Sylow 2-subgroup, and compare with a central involution of the Sylow subgroup. Thus the compatibility and interpolation construction of [sd-six §3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-six.md) applies verbatim from (11) onward. It gives a selection of global rows with
\[
                \xi(i f)=[\xi\text{ selected}]\,\xi(i)
\tag{12}
\]
and the corresponding evaluations at $io$ for odd-order $o\in H$. In particular inductions from the span of these twelve rows supported on the 2-section of $i$ have only selected constituents. The projection uses the transported coefficients on odd elements with even centralizer, zero elsewhere, followed by interpolation on the ordinary scalar eigenvalues with the test values zero and one included. It needs no condition that $K$ be abelian.

For $c\in E^\#$ put
\[
      V_u^c=\sum_{\mu}\mu(c)R_{u,\mu},\qquad
      W_u=\operatorname{Ind}_H^G V_u^i.
\]
The $V_u^i$ are supported on the 2-section of $i$ by the local table. Induction is isometric there since any conjugating element carrying a supporting element to another must preserve its involution power. The $W_u$ have norm squared four, pairwise inner product zero and degree zero. Each therefore has four distinct constituents with coefficients $\pm1$. A double single row could not have degree zero.

The $V_u^j$ are supported on the $j$-section within $H$, and $V_u^j(jc)=4\theta_u(c)$ for $c\in K$. Indeed the sum over $\mu$ retains only the first torus term, since the swap sends $j$ to $ij$. Summing over the conjugate fibers of the involution power $j$ gives
\[
 [\xi,\operatorname{Ind}_H^G V_u^j]
       =\frac1{|K|}\sum_{c\in K}\xi(jc)\overline{\theta_u(c)} .
\]
The factor is $4/|C_H(j)|=1/|K|$, even when $K$ has nontrivial conjugacy classes. The right side is congruent modulo two to $[\xi|_K,\theta_u]$ by taking the difference of the $j$-eigenspaces in place of their sum. This latter multiplicity is independent of $u$ by the $N_G(E)$ action. On the left switching $j$ to $i$ preserves the parity by the sign coefficients. Thus all $W_u$ use the same four global constituents.

Write $C_{au}$ for their signs, where $\xi_a$ are the four actual irreducibles. The three orthogonal sign columns have coordinatewise product perpendicular to them. Since the positive degree vector is also perpendicular, the product is a constant sign $\eta$ and all four degrees are equal, say to $d_*$. By (12),
\[
                  \xi_a(i)=(h+1)\sum_u C_{au} .
\]
Taking the trace of the squared average of all involutions on $W_u$ now gives $8\eta(h+1)^2/d_*$. For completeness, the square of the sum of the three signs has constant diagonal part and twice the sum of the three pair products. Multiplication by column $u$ and summation over $a$ retains just the pair outside $u$, with signed sum $4\eta$.

For the other count fix the involution power $i$ of a contributing product. Both factors centralize $i$ by inversion of their product. Neither factor can be $i$ itself as then the product would be another involution. There are $e h(h+1)$ noncentral involutions in $H$, all conjugate there. There are $r$ choices for the distinguished involution. The local class-sum trace, divided by $r^2$ and multiplied by $r$, is therefore
\[
        \frac{e^2 h^2(h+1)^2}{r}
              \sum_\mu\mu(i)\frac{(\mu(j)+\mu(ij))^2}{h+1}
       =\frac{8e^2 h^2(h+1)}{r}.
\]
Consequently
\[
                        d_*=\frac{|h+1|\,r}{h^2 e^2}.
\tag{13}
\]
Both the character values at $j$ and the coefficients at $i$ are those of the quotient rows because the three extensions are linear and trivial on $E$. In particular no coprimeness between $e$ and $r$ is needed.

## 10. The signed degree and equality

Integrality of (13) forces
\[
        \nu_p(X)+\nu_p(X-1)-2\nu_p(X-h)\ge f .
\tag{14}
\]
This follows by substituting the displayed index formula of §1 and using $p\nmid(h^2-1)$. Thus $X\equiv1\bmod q$, or $q^3\mid X$. Indeed if $p\mid X$ with valuation at most $f$, (14) is impossible. A larger valuation gives $\nu_p(X-h)=f$.

Here is the short divisor argument of [sd-regular §3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/research/cfsg-mm0-progress/B2/lowrank/sd-regular.md) to make explicit which hypotheses are in use. If $X\equiv1\bmod q$, then $D=q^2-X$ divides $q^2-1$ and $D\equiv-1\bmod q$. For $D>0$ use $D\ge q-1$ and the positive complementary divisor at most $q+1$ and congruent to $1\bmod q$. For $D<0$, $-D=1$ gives even $X$ and otherwise $-D\ge q+1$ with complementary divisor at most $q-1$ and congruent to $-1\bmod q$. This leaves $X=1,q^2\pm q+1$. The first is excluded. Of the others only $q^2-h+1$ is $h\bmod4$. Then $X-h=(h-1)^2$ has 2-part four, contrary to $X-h\equiv2m\bmod4m$.

Hence $X=q^3 u$ for a nonzero integer $u$ with $1-qu\mid q^2-1$. For $u>0$ the complementary divisor to $qu-1$ is $1\bmod q$ and at most $q+1$, so $u=q$ or $1$. The option $q$ contradicts the congruence modulo four. For $u<0$ the complementary divisor to $1-qu$ is $-1\bmod q$ and at most $q-1$, forcing $u=-1$. The sign is fixed by $X\equiv h\bmod4$. We obtain
\[
                    X=h^3,\qquad X'=-(h^2+h+1).
\]

If $\delta=1$ take $\chi=-\widehat B_1$ of degree $q^2+q+1$. By (8) with $\epsilon=-1$ and the $b-1$ contributions (6), each with $n_\lambda=1$, the total lower bound is
\[
         2sb(q+1)+(q+1)+1=q^2+q+1 .
\]
If $\delta=-1$ take $\chi=-\widehat P$ of degree $q^2-q$. By (9) and the same contributions the total lower bound is
\[
                      2sb(q-1)-(q-1)=q^2-q .
\]
In both cases equality leaves only the trivial $O$-character and the required linear $H$-invariant $O$-characters. All of them extend to linear characters of $H$ trivial on $E$. In particular $O$ is abelian by faithfulness of $\chi$, and $[H,O]=1$ by invariance of its weights. This proves (C) and in fact the stronger conclusion $O\le Z(H)$ in this case.

## 11. Arithmetic checks and remaining cases

The entire argument is on preserved finite arrays. The projective action has $q+1$ points. Character restriction, induction, tensor multiplicities, averages on cosets and ordinary matrix entries use the simultaneous lists of Volume I, Chapter 3. The extension construction of §4 adjoins at most $|H|$ roots of degrees at most $|O|$ by its field-quotient lemma 3.3, with the intertwiners obtained by linear systems. Its auxiliary odd central extension has at most $|Y|\,n_\lambda |O|$ entries as elements. Equality on ordinary character lists can equally be checked by restriction once existence is established. In §7 the needed torsion exponent divides $k$ and the translation weights split in the finite field extensions of Volume I, Lemma 3.2. All uses of modular reduction and interpolation in §9 are the same fixed finite operations as in the cited projection notes. In particular no induction through groups of unbounded size is added. Formula (14) and the estimates in §§6–8 can be read using cross multiplication and prime-power divisibility.

At $q=7$ the worst Borel multiplier in (10) is $5/2$ and the final bound in §8 is $103>98$. At $q=9$ the bound for a nonlinear label is $\tfrac73\cdot80-27+4>162$. The possible odd central extension at $9$ is removed by the outer involution in §4. The final actual degrees used for saturation at $7,9$ are $57,72$ respectively. If $q=7$ and $b>1$ the later scalar-index argument rules the branch out. This is consistent with a conditional proof here.

The proof only treats $\Gamma=1$ and $b>1$. For $b=1$, (7)–(9) remain valid but there is no nontrivial six-character orbit of the specified kind, so (13) does not follow. For nontrivial $\Gamma$ the quotient of $K$ by $A_i$ is no longer cyclic. One cannot substitute the same $D_i$ or assume that the forced labels of $A_i$ are linear.
