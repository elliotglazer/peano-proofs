# Involutions and displacement in the double cover

## L1. Reduction to the perfect part

Let $J$ be a nonabelian simple table supplied with a tag-3 certificate at index 19, 20, 24 or 25. Let $\pi:K\to J$ be **any** finite central extension with kernel $Z$. Since $J$ is centerless, $Z=Z(K)$. Its terminal derived subgroup $U$ maps onto $J$, by perfectness of $J$, so

$$
             K=UZ,\qquad U\cap Z=\ker(\pi|_U).
$$

In particular every automorphism of $K$ preserves both $U$ and $Z$. By [M7](Perfect.md) the intersection is trivial at 19 and 25. At 20 its order divides three. In these three rows every involution of $J$ has a unique involutory lift in $U$. Conjugation preserves such lifts exactly, so lifts in $K$ of two commuting involutions commute, and any automorphism of $K$ fixing an involution downstairs fixes its distinguished involutory lift in $U$. For an automorphism $\tau$ of square one, even the full map $C_U(\tau)\to C_J(\tau)$ is onto by [C4](Covers.md), since its obstruction is elementary abelian and a section of the odd kernel. Here and below a fixed subgroup downstairs refers to the induced action.

At 24 the same conclusions hold if $U\cap Z=1$. Suppose henceforth it is $\langle c\rangle$ of order two. We give a displacement by an **inner** involution and then a procedure on the supplied words for all squares, commutators and fixed lifts. Neither argument assumes a theorem about the identity of the simple group at 24. The separate [Q3](Sharpness.md) addresses existence.

## L2. An inner involution with index loss two

Choose the normalized lifts of [M3, M8](Perfect.md) in $U$. Thus the ninth powers of $edcfghi$ and $edcfijk$ have values $1,c$ respectively. Use the nine-letter subdiagram of [T11 D4](../T11/Diagrams.md), with letters $\mathrm A,\ldots,\mathrm I$, involutions and pair relations as in [C2](Covers.md), and **only** the spider as additional relation. Denote its group by $Y_{332}$. It is

$$
              Y_{332}\simeq F_0\times C_2,
$$

where $F_0$ is the stabilizer of point zero for the $31671$-point action in C2. In fact these letters in the ten-letter $Y$ of D4 generate $F_0\times C_2$, since they generate $F_0$ on projection and include the ninth power $z$ giving the parity factor. The upper bound in D4 after removing the first factor $31671$ is exactly $2|F_0|$, proving the displayed isomorphism.

Send the nine letters in order to the normalized lifts of

$$
                           hgfeijkdc .
$$

The pair relations are those of the subdiagram, and the spider base $efgeijedc$ is a cyclic rotation of $edcefgeij$. The two ninth powers in this alphabet, in order, are

$$
             (\mathrm{DHICBAE})^9,\qquad
             (\mathrm{DHICEFG})^9 .
$$

In $F_0\times C_2$ they have values $(1,\epsilon)$ and $(u,\epsilon)$, where $\epsilon$ is the nonidentity parity element and $u$ is the involution of $\mathcal D$ labeling point zero. The [direct comparison](inner.mjs) evaluates the first coordinates on every point. For $u$ use the conjugator from $11589$ to zero in C2. Both second coordinates follow by odd length. Thus the map kills the parity factor and induces

$$
                  \phi:F_0\longrightarrow U,\qquad u\longmapsto c.
$$

We need no faithfulness assertion for $\phi$.

The $23$ vectors of [S2](Characteristic.md) include $1,2,4,8,16,32,63$, whose binary sum is zero. Conjugate these seven commuting labels so that the first is $u$. We obtain distinct commuting members $u,a_1,\ldots,a_6$ of $\mathcal D$, with

$$
                    a_1a_2a_3=u a_4a_5a_6 .
$$

Every ordered quadruple of distinct commuting labels is conjugate to every other. Indeed [C2](Covers.md) supplies transitivity on the first two. The next two stabilizer orbits in S2 attain the **whole** available sets, of sizes $695-2=693$ and $183-3=180$. Thus some $g\in F$ carries $(u,a_1,a_2,a_3)$ to $(u,a_4,a_5,a_6)$. Since $F_0=C_F(u)$ by the injective equivariant labeling, all seven labels and $g$ lie in $F_0$.

Set $t=\phi(a_1a_2a_3)$ and $y=\phi(g)$. Then

$$
                            t^2=1,\qquad t^y=tc .
$$

In particular $t$ is noncentral and an involution, its image in $J$ is an involution, and $y^t=yc$. We may take $y$ of 2-power order by raising it to the odd part of its order. We do not require $y$ to have order two. The image of $y$ centralizes that of $t$, but no lift centralizes $t$, since all lifts differ by the central kernel. On $U$ the obstruction of C4 takes values in $\langle c\rangle$ and is nontrivial. On $K=UZ$, multiplying by a central element does not change centralization of $t$. Hence

$$
               [C_J(\pi(t)):\pi(C_K(t))]=2 .
$$

This is a genuine loss for conjugation by an involution. In addition, M8 exhibits an automorphism of square one interchanging the two involutory lifts of a **fixed generator** in $U$. These examples do not specify which automorphism occurs in a field test. The contradiction in C5 is independent of either choice.

## L3. A test for the double cover from an arbitrary accepted witness

Use the representatives $u_j$ and the supplied derivation of each signed right transition $u_j a\equiv u_{j\bar a}$. Work over $\mathbf F_2$. Let $r(j,a)$ be the parity of insertions and deletions of the relator $(edcfijk)^9$ or its inverse in this derivation. Every other step contributes zero. If a move admits more than one position, choose the first valid one. This convention has no effect in an actual normalized cover since the ratio of the evaluated endpoints is determined. A signed inverse pair and all the other relators have value one there.

For $j,k\in J$ walk the signed representative $u_k$ from $j$ by right multiplication. Let $b(j,k)$ be the sum of the encountered $r$ values, evaluated at each current element and next signed letter. If a normalized perfect double cover exists then its elements have unique coordinates $u_j(x)c^e$ in the lifted generators $x$, and multiplication is

$$
                 (j,e)(k,f)=(jk,e+f+b(j,k)).                  \tag{4}
$$

Indeed any one transition has residual value $c^{r(j,a)}$, since this is the product of the central residuals of the moves in it. Multiply successively along the signed word $u_k$. This also gives the coordinates $(\bar a,r(1,a))$ of every generator.

Conversely the following finite test decides whether a perfect double cover exists over this input.

1. Check $b(1,j)=b(j,1)=0$ and $b(j,k)+b(jk,l)=b(k,l)+b(j,kl)$ for all entries.
2. In (4) assign each positive letter $a$ the value $(\bar a,r(1,a))$, and each negative letter its inverse. Check that all $69$ listed words give $(1,0)$ except $(edcfijk)^9$, which gives $(1,1)$. Check each $u_j$ has value $(j,0)$ and each signed letter has the claimed second coordinate.

Necessity follows from the preceding paragraph and M3. If the tests pass, (4) is an associative operation with identity and inverses. For example $b(j,j^{-1})=b(j^{-1},j)$ follows from the cocycle test, giving both inverse identities. Its central kernel has order two. The generators generate by the representatives and the nontrivial residual. The connected tree and the first odd relation show that this group is perfect. Thus a failed test also rules out a nontrivial perfect central extension at 24, by the bound in M7. This procedure works without choosing an abstract presentation solver. It does not assert that tests on a particular earlier set of large catalogue derivations were run.

## L4. Reading the lift data

When the cover exists identify it with (4) by the preceding equality. For an involution $j$ the square of either lift in $U$ is $c^{b(j,j)}$. For commuting $j,k$ the commutator of any lifts in $K$ is

$$
                          c^{b(j,k)+b(k,j)} .
$$

On an elementary subgroup of $J$ this exponent is alternating bilinear by the commutator identities with central values. It is the polarization of $j\mapsto b(j,j)$ by squaring a product of lifts. These formulas include elements outside the distinguished subgroup of C1. For arbitrary $Z$, a lift $u_j(x)d$ with $d\in Z$ has square $c^{b(j,j)}d^2$ when $j$ is an involution.

For an automorphism $\tau$ of $J$ the unique lift to $U$ from [Q4](Sharpness.md) has form

$$
                     (j,e)\longmapsto (j^\tau,e+\lambda(j)).
$$

Determine $\lambda$ by the equations

$$
 \lambda(1)=0,\quad b(j,k)+\lambda(jk)
     =\lambda(j)+\lambda(k)+b(j^\tau,k^\tau).
$$

They express exactly preservation of (4). Two solutions differ by a homomorphism $J\to C_2$, so there is at most one, and Q4 supplies existence. If the automorphism comes from one on $K$, the restriction is necessarily this lift. For $j^\tau=j$ the displacement of $u_j(x)$ is $c^{\lambda(j)}$. In $K$ a fixed involutory lift of such an involution exists exactly when some single $d\in Z$ satisfies

$$
            d^2=c^{b(j,j)},\qquad d^{-1}d^\tau=c^{\lambda(j)} .
$$

The single correction in both tests is essential, as in C4.

## L5. Arithmetic

The nine-letter comparison is fixed and transferred as in [T11 D6](../T11/Diagrams.md) and [M6](Perfect.md). The homomorphism $\phi$ uses the actual normalized lifts, with centrality only in the subgroup on which it is used. For L3 the scans use the lengths of the **supplied** derivations. Listing each move and its residual requires only successive word comparisons, and (4) has $2|J|$ elements. The cocycle test requires at most $|J|^3$ triples. Exhausting binary lists for $\lambda$ requires at most $2^{|J|}$ trials. The square and displacement tests use at most $|Z|$ corrections for each involution. All are primitive recursive table calculations and list inductions as in C6. This gives the stated procedures and implications in $I\Sigma_1$.
