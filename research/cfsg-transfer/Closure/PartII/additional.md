# Part II · Second check of the hypotheses at the joins

For the closing reading I checked the following ways that a result could be used outside its scope. The numbers and lines refer to [the assembled thirteen chapters][1], unchanged in the first edition. Part I references use [that paper's tagged version][2]. This record supplements the thirteen chapter readings. It concerns use of the mathematics, including in the last two chapters.

### E1a · Induction on a variable group

The potential error in [1.19][3] is to establish $R$ for one chosen stabilizer at a smaller position and then to use the answer for an unrelated pair. The stored conclusion is an isomorphism of the whole section. Given $A<G$ and $B$ strongly embedded in it, conjugation and the odd kernel first give a *particular* strongly embedded $(B\cap L)/O(L)$ in $L/O(L)$ if $L=L(A)$ has a four. The isomorphism on the stored position carries this particular subgroup to some strongly embedded subgroup of the model. In [2.8][4] the normalizer of a Sylow subgroup contained in it is a point stabilizer, maximal by double transitivity. This proves the assertion for this subgroup regardless of which isomorphism was stored. It also determines a point with exactly this preimage stabilizer. Thus $gB\mapsto\phi(g)b$ in the simple case is well defined and injective, as well as surjective.

The order that decreases is $|L/O(L)|$, even if its presentation in the original group uses a large subgroup. Trivial and rank-one cases never request these data. Once the list has been filled, applying it to $X$ or $L(X)/O(L(X))$ takes no new induction step. Choosing the next subgroup is allowed to depend on entries already constructed. No assertion of induction over all enumerations of the ambient universe is needed. This also explains why using the smaller point action in 4.12 and 7.10 is legitimate.

### E1b · Which parts of the odd-order argument survive in an even group?

* In [3.3–3.4][5] the quotient with trivial $p$-core has an odd nilpotent normal subgroup of order prime to $p$ and a separate normal two-subgroup. For the former the operator has prime order $p$ in characteristic $p$, exactly the square-zero prohibition of I.4.3. The two-subgroup requires the new argument in 3.2, including the restriction at three. The subsequent replacement I.4.5 takes place in an odd $p$-group. Formula I.4.6 itself is invoked only on the odd-order branch. Example 3.5 precludes using the unrestricted even version.
* In [5.5][6] the operator's prime order is **different** from the characteristic, with the involution operator handled directly. For each prime of its odd operator group image the invariant Sylow is nilpotent and its order is prime to both primes. A nontrivial commutator would give a fixed vector after splitting by I.4.3. Rank of the difference matrix is invariant under field extension. Thus a fixed vector exists over the original field as well. No analogous inference for an even operator group occurs in 5.13. The matrices of 5.6 explain this restriction.
* In [7.2][7] the solvable case only needs 3.4 for $r\ge5$. In the reduction modulo $B=O_r(L)$ an invariant Sylow $\bar T$ over each prime of $\bar K$ suffices. The full preimage of $\bar T\bar P$ could equal $L$, but it is solvable by the series with factors $B,\bar T,\bar P$. Its complement centralizes $B$. Taking one such complement per prime proves surjectivity $C_K(B)\to\bar K$ by divisibility of the order of the image. The kernel $Z(B)$ still has to be removed, and I.2.19 does this. The subsequent use of 5.3 in 7.3 involves only the two-prime assertion, already proved for all groups without the later assumption about a normal supplement.
* In [7.5][8] the ambient linear group is the faithful image after removing the kernel. Its normal $r$-subgroup is an odd $r$-group. [I.4.11][9] is stated in a chapter containing a minimal-counterexample argument. The proof of that lemma uses only an odd prime and a noncyclic $r$-group. In detail, lift a central line modulo a largest cyclic normal subgroup $D$. The lifted group has class at most two with commutators of exponent dividing $r$. Thus raising to the $r$th power is a homomorphism there, since $r$ divides the binomial coefficient $\binom r2$. Its image is $D^r$ by maximality of $D$ and its characteristic kernel has order $r^2$. No hypothesis about proper subgroups of a simple group appears. The normal plane is needed only inside the $r$-group, precisely where 7.5 uses it.

### E1c · Coordinates, actions and parameter exceptions

The central involutions determine the field for the multiplications. The two nonabelian alternatives need more than the abstract root group law. For order $q^2$, [10.3–10.6][10] first exhaust the elements of order four using ordered pairs. After the change of field coordinates, the identity $\theta^2=2$ in exponent notation forces $2i-1$ to be a positive multiple of $n$ with $i<n$, so $n=2i-1\ge3$. The reversal formula has separate checks when either of its two auxiliary parameters is zero. For order $q^3$, the trace $\alpha$ on the projective charts and $\epsilon$ on the two-dimensional quotient are initially different variables. [11.7–11.9][11] obtains their equality after the odd-order field automorphism is eliminated. No choice of matching bases can be made in advance. The central coset and the value at zero require the separate verification in 11.12–11.14. In both cases taking inverses on both sides of the right action gives the left permutation isomorphism. This avoids substituting agreement of degrees or a bijection reversing multiplication.

### E2 · Two successive isomorphisms

The projective model $H/S$ and the prescribed quotient $H'/Z(H')$ need not have the same elements as labelled sets. Since the input in [2.11–2.12][12] gives simplicity and noncommutativity of the former, perfection gives $H=H'S$ and centerlessness gives $Z(H')=H'\cap S$. The projection of $H'$ therefore induces an isomorphism **from** the prescribed quotient. Choose its inverse by taking the first derived representative of a scalar coset and then its central coset label. The given input isomorphism followed by this inverse has precisely the direction required at [12.5–12.6][13]. At $q=4$ in the linear case the order and even action on five points give the entire alternating group. The unitary case at that same $q$ instead has 65 points and uses the twisted row. At odd exponent three the Suzuki parameter uses $f=3$ with a zero in the rank position of the index. The graph counts are used only after recognition. The empty graph is preconnected, and an abelian input of order two uses tag zero.

### E3 · Which centralizers are controlled?

The [completion corollary I.11.3][14] is downstream of the odd-order proof. The seven values on an eight are centralized by their respective lines and invariant under the eight. Local balance gives both inclusions for each pair of lines. To generate the join from a given four, apply the coprime generation theorem to that four acting on *each* value. This does not assume odd order of the join before completion. To go from the four to all lines in larger rank, use the same four in each rank-three enlargement. In [13.5][15] the prime is two and the odd values are $O(C_G(t))$, with no oddness or solvability required of $G$.

In [13.8][16] an odd group $Y=W^g$ normalized by $R$ need not contain $\theta(u)$. For $y\in C_Y(u)$ it suffices that $y^{-1}y^z\in Y\cap\theta(u)$ and that $z$ normalizes both factors of the intersection. The coset in $Y$ is an invariant odd **set**. It therefore has a fixed member in $C_Y(z)\le W$, which puts $y$ in $W$. The prior argument showing $\pi_u(U)\le Q_u$ uses an odd-order kernel element one element of $Q_u$ at a time, since it fixes the central involution. No constancy of the central factor as the element of $Q_u$ varies is required.

In [13.10–13.11][17] the square test is local to the centralizer. For an isolated four $\langle z,v\rangle$ the square root of $z$ in $C_S(v)$ belongs to the later Sylow subgroup of $D_v$. This puts the transported $z$ in $T$, because every square in $S$ lies in $T$. If the new four is still isolated, its intersection with $T$ is the central line. Thus the transported $v$ is outside $T$. Its centralizer in $S$ would have rank two. The choice of transport makes this centralizer Sylow in $D_{v^g}$, which has an eight by the hypothesis on $v$. The contradiction needs a global eight through $v$, even though the four used initially has none in $S$. Fusion realizes the transporter on both generators together. The later normalizer argument then uses a four of $R$, without any assumption that it is invariant under its normalizer in $D_t$.

Finally [13.14][18] uses the nonsimple assertion $T(A,B)$ in its rank-at-least-two case. The image of $B\cap L(A)$ is normal in the point stabilizer, so its unique regular Sylow two-subgroup is normal there. An odd normal subgroup centralizes it, hence is free away from the base point in the faithful image. This forces its order to divide a power of two. The kernel is exactly $O(A)$, which proves the equality of the *original* odd cores. For [13.15][19] lift involutions first and then fixed cosets of the odd kernel. The characteristic-two test concerns $G/O(G)$. In the simple case perfection gives coverage and $O(G)=1$. [Example 13.16][20] has trivial global odd core but one extra subgroup of order five. It rules out silently deleting coverage in the general assertion.

[1]: https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/Embedding
[2]: https://github.com/elliotglazer/peano-proofs/tree/public-v1.41.0/research/cfsg-transfer/OddOrder
[3]: ../../Embedding/01-reduction.tex#L787
[4]: ../../Embedding/02-models.tex#L709
[5]: ../../Embedding/03-transitivity.tex#L113
[6]: ../../Embedding/05-frobenius.tex#L182
[7]: ../../Embedding/07-root.tex#L78
[8]: ../../Embedding/07-root.tex#L248
[9]: ../../OddOrder/04-uniqueness.tex#L793
[10]: ../../Embedding/10-suzuki.tex
[11]: ../../Embedding/11-unitary.tex
[12]: ../../Embedding/02-models.tex#L873
[13]: ../../Embedding/12-recognition.tex#L195
[14]: ../../OddOrder/11-conclusion.tex#L64
[15]: ../../Embedding/13-cores.tex#L180
[16]: ../../Embedding/13-cores.tex#L277
[17]: ../../Embedding/13-cores.tex#L391
[18]: ../../Embedding/13-cores.tex#L527
[19]: ../../Embedding/13-cores.tex#L580
[20]: ../../Embedding/13-cores.tex#L636
