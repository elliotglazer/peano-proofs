# Marked choices in the first rank-three recognition

This supplements “From failure of locality to recognition” in [the first outcome](section.tex) and [the application ledger](../T22.md), §§7–8. Source paths are relative to [RankThree/PartOne at the pinned revision](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG/RankThree/PartOne). All valuations below are on nonzero integers and can be taken by bounded divisibility tests.

## 1. One transvection on the whole elementary group

At `KF/F128Plug` 23–58 use the witness $c_X$ for the moving component $J=X$ in the theta family. It may differ from the original $c$. Here $p\ge5$, $J$ is quasisimple, $p\nmid|Z(J)|$, $a,d\in A\le E$ with $a$ inducing a field automorphism and $1\ne d\in J$. The elementary group $E$ normalizes $J$. The nontrivial $A$-invariant 2-subgroup in $J$ comes from the zero-star condition. Take one $E$-invariant Sylow $p$-subgroup $P$ of $J$ by counting Sylow orbits modulo $p$. Then $d\in P$ since it normalizes $P$ and belongs to $J$.

For rank one $P$ is cyclic. If $a$ centralizes $P$, the image of $P$ in $T=J/Z(J)$ is a Sylow subgroup contained in the fixed residual $N$ by the fixed $p$-element clause. A nonidentity element of $Z(N)$ would generate a nontrivial solvable subgroup normalized by $N$, contrary to `KF/F128Lie` 20–60. Compare the two order formulas over $Q^p$ and $Q$, where $Q=2^f$. For $\epsilon=\pm1$, $x>1$ prime to odd $p$,
$$
 v_p(x^p-\epsilon)=v_p(x-\epsilon)+[p\mid x-\epsilon].
$$
Use Fermat if $p\nmid x-\epsilon$. Otherwise write $x=\epsilon+p^s b$, $p\nmid b$. The first binomial term after the constant has valuation $s+1$, the others at least $s+2$. This also treats the third and sixth cyclotomic factors by division at $x^3$ and $x$ since $p\ne3$. In `KF/F128Order` 239–281, 315–327, 482–583, 600–803 at least one numerator factor gains since $p\mid|T|$. Only the linear and unitary central divisors $\gcd(n,Q\mp1)$ can subtract a gain. If they do, they subtract one, $p\mid n$, $p\mid Q\mp1$, and **every** factor of index $2,\ldots,n$ gains with $n\ge5$. The extra factor two at the Tits group is harmless. Thus $v_p(|T|)>v_p(|N|)$, a contradiction.

Consequently any generator $y$ of $P$ is moved by $a$. Write $|P|=p^k$. Each $e\in E$ sends $y$ to $y^u$ with $1\le u<p^k$ and $u^p\equiv1\bmod p^k$. Either $u=1$ or the same calculation gives $p^{k-1}\mid u-1$. Hence $[y,E]\le\Omega_1(P)=\langle d\rangle$, as required in `KF/F128Cyclic` 129–187.

In higher rank $1\ne c_X\in E\cap C_G(J)$ supplies the local rank bound and the automorphism bound for **each** $e\in E$ by `KF/F128Rk2` 126–135. With these hypotheses `KF/F128Syl` 15–32 and `KF/F128Assemble` 18–31 give
$P\simeq(\mathbb Z/p^h)^2$, $h\ge2$, and the corresponding Sylow shape of exponent $p^{h-1}$ on the fixed residual. The Sylow isomorphism on passage from $J$ to $T$ holds because the central kernel has order prime to $p$. Hence $|C_P(a)|\le p^{2(h-1)}$. Write the action as $1+D$. Modulo $p$, $D^p=0$, so $D^2=0$ there by dimension two. Modulo $p^2$, $(1+D)^p=1$ now gives $pD=0$, since $D^p$ is divisible by $p^{\lfloor p/2\rfloor}$. If $p^s$ is the exact common divisor at $p$ of the entries of $D\ne0$, then $1\le s<h$. The first term $pD$ cannot cancel modulo $p^{s+2}$ if $s+2\le h$. Thus $s=h-1$, and the centralizer bound gives $DP=\Omega_1(P)$. Choose $y$ with $aya^{-1}y^{-1}=d^{-1}$.

The outer action of $e$ is a power of that of $a$, since otherwise these commuting actions give the forbidden plane in `Sec66T_K2`. The resulting inner action of $ea^{-i}$ on $T$ lifts to an inner action on $J$ by perfection. Its restriction to $P$ is trivial since $N_J(P)/C_J(P)$ is a $p'$-group for abelian Sylow $P$. So $yey^{-1}e^{-1}=d^i$ for the **same** $y$, and $y$ commutes with $d$. See `KF/F128Act` 279–307 and `KF/F128Rk2` 136–170.

## 2. Avoiding any iteration of wreath products

At `KF/F128Cls` 61–123, `KF/F128Sp` 44–55 and `KF/F128SU` 73–91 the Weir model uses a floor quotient at most one. Its base-$p$ digits are empty or $[1]$. One can bypass even the Sylow description. In the characteristic-two applications extend the ground field by degree $p-1$ to split the $p$th roots. The weights of a faithful elementary $p$-group span its dual. Each independent weight requires a separate line of weights, hence separate dimensions for the following permutations.

* For $\mathrm{GL}_n(q)$ multiplication by $q$ requires $d=\operatorname{ord}_p(q)$ dimensions per line.
* For $\mathrm{Sp}_{2n}(q)$ the alternating form adds negation. The cost is $d$ for even $d$, $2d$ for odd $d$.
* For $\mathrm{GU}_n(q)$ over the field of order $q^2$, the dual is the $q$-twist. Multiplication by $-q$ requires $\operatorname{ord}_p(-q)$ dimensions.

Dividing the dimension by the corresponding cost gives precisely the floor bound used in each case. Rank at most one implies cyclic Sylows at odd $p$, so subgroups and projective images also have rank at most one. All the tests here use at most the natural dimension many independent eigenspaces and a field of size at most $q^{2(p-1)}$.

There is a borderline test at `KF/F128OmegaRank` 28–44, 90–117. In $\Omega_8^-(q)$ where $p\nmid q\pm1$ we have $d>2$. The pairing bound allows two independent weights only for $d=4$. Then each occupies a full orbit of four containing its negative, so the natural space is an orthogonal sum of two nondegenerate irreducible four-spaces defined over $\mathbf F_q$. On each space choose an element whose indicated weight is nontrivial. It acts freely on nonzero vectors, so $p$ divides the number of nonzero singular vectors. Plus type gives $(q-1)(q+1)^2$, impossible. Both spaces would have minus type and their sum plus type. Scalar isometries are trivial in characteristic two. This proves the required projective rank bound as well.

## 3. The auxiliary prime and the terminal pair

For `K1327/Final` 45–223 with $p\mid q+1$, $q=2^f\ge4$, choose any prime $r\mid q-1$ by search up to $q-1$. In particular $r=3$ works at $q=4$. The chain input at $r$ has no selected-prime hypothesis. The group $J$ of `K1327/Basic` 15–16 is generated by the **original** $p$-elements in $C_G(R)$. Use `K1327/Assemble` 172–188 to remove its solvable core before passing to the marked unitary pair.

In the centerless linear four-space component use one generator of $\mu_r$ to identify the auxiliary torus $F$ with
$$
 \{(x_0,x_1,x_2,x_3)\in\mathbf F_r^4:\ \sum x_i=0\}.
$$
Write $b_{ij}=e_i-e_j$, $v=(1,1,-1,-1)$, $R=\langle v\rangle$. The nodes $K_1,K_2$ are blocks $01,12$. The third is centerless, contains $R$ and centralizes both $01$ and $23$. Thus the three intersections $F\cap K_i$ are the lines of $b_{01},b_{12},v$ and the centralizers in $F$ are the kernels of
$$
 x_0-x_1,\qquad x_1-x_2,\qquad x_0+x_1 .
$$
Indeed the last kernel is spanned by $b_{01},b_{23}$, with complement $R$ since $2\ne0$. Any element of that kernel lying in $K_3$ belongs to $Z(K_3)$, proving both assertions at the third node. The forms are pairwise independent and each takes value two on its own generator. The third takes value one on $b_{12}$. This checks all single and pair indices, the direct decompositions and the required noncentralization in `K1320/L4CT` 61–75, 145–189, including at three. The action on the terminal pair requires no inclusion of $F$ inside that pair.

Use the same lift of $(012)$ on both blocks, recovering $J$ and the original $I$ as in [the recognition check](Reading.md). The final call `S12/Sec1320` 474–490 retains $p\mid q+1$. Separately, the witness replacement at `S12/Skeleton` 69–89 keeps both $p$ and $E$ fixed.

## 4. The unitary six-space exclusion

Two additional uses of [the chain inputs](../T24/Completion.md) at `K1320/UThree` 74–108 and `K1320X/UThreeFive` 75–113 have nodes in order $t_3,t_2,t_1$ with degrees $2f,2f,f$. Here $p\mid q-1$, $p\ge5$, $f\ge3$. Use the noncentralization test in the swapped orientation. In the latter application the terminal subgroup is $w^{-1}xK_t x^{-1}w$, with the same transport as for the unitary four-space edge. The three perfect nodes generate $I$ and the identification is on $I/Z(I)$.

At `K1320/RankU6` 23–43, 130–254 the multiplier bound gives $|Z(I)|\mid\gcd(6,q+1)$. A prime $s\ge5$ dividing $q+1$ exists unless $f=3$. Indeed if $q+1=3^a$, reduction modulo eight forces $a$ even. Then $3^{a/2}-1$ and $3^{a/2}+1$ are powers of two differing by two, hence two and four. For $s\ge5$ the norm-one diagonal $s$-torsion of determinant one with the first two entries equal has rank four and centralizes the swap of those entries. It meets the scalars trivially. Lift through the central kernel by taking a Sylow $s$-subgroup of the preimage and an involution over the swap. Commutators vanish since they are central and have coprime exponent bounds.

At $q=8$ a kernel of order three gives the full special unitary cover by perfection and the multiplier order. Use the same diagonal group with $s=3$ in that cover. For the projective group itself use exponents $z_i$ modulo nine on a generator of $\mu_9$, with $z_0=z_1$, all residues equal modulo three, and $\sum z_i=0$ modulo nine. There are $3\cdot3^4$ choices, from a common residue and four freely lifted entries before the last is forced. Cubes are scalar and the scalar kernel has order three. The projective image thus has elementary rank four and still centralizes the involution. In every case this contradicts $e(G)=3$.

The prime calculation also applies to `KF/F128SU` 145–161 with field exponent $pf_0\ge5$. No primitive prime divisor is required.

## 5. The cyclic group at three in the Hessian branch

At `S12/Final` 150–156 the Griess input, row one, 10.7, 10.9, 12.2 and the pair assertion are all present. Consequently in `N143/Final` 24–41 one may end the entire $q\equiv2\bmod3$ case before testing $3\mid |C_G(E)|$. Indeed `HESS/Final` 169–205 takes those inputs, the Hessian context, $p\mid q-1$, the projective degree-three model and this residue alone. Its output contradicts `HESS/Final` 123–161 by [the root subgroup argument](../T23/Departures.md), Case 22.

Keeping the split also works. In `N143/CaseB2` 100–124, 187–213 the cyclic 3-group $U$ contains $x$ of order three and is normalized by $z_0$ with $z_0^3=1$. Applying §1 at three gives $[z_0,U]\le\Omega_1(U)=\langle x\rangle$. Hence $U$ normalizes $\langle x,z_0\rangle$. This gives the full exponent calculation of `N143/CaseBGroup` 152–235 in a single operation on the generator at the given order.

## 6. Least powers at five

In `S12/Sec1511AutSz` 34–62, 96–107, 147–165, $E=\Omega_1(P)$ is elementary of order 25 and $t\in T=P\cap S$ is chosen to act nontrivially on $E$. Already $t^{25}=1$ since $|T|=25$, bounding the least exponent $j$ with $t^{5^j}\in C_H(E)$ by two. In fact $j=1$, since $P$ normalizes $E$ and the 5-part of $|\mathrm{GL}_2(5)|=24\cdot20$ is five. Thus $t$ itself witnesses the required order modulo the centralizer. The separate minimum in `KF/R12Unitary` 363–391 is bounded by five from the outset, by applying the five linear factors of $X^5-1$ successively to the given nonzero vector.
