# A split odd projective line in the quotient of the maximal local

Use the [project hypotheses](PROJECT.md) and the notation of [LS](Layer.md) at either prioritized prime. Here $p$ is the defining characteristic of a projective line in $D=H/O_{p'}(H)$.

**Theorem SL.** Suppose
$$
        I=\mathrm{PSL}_2(q)\le D\le \mathrm{P}\Gamma\mathrm L_2(q),
     \qquad D\cap\mathrm{PGL}_2(q)=I,\qquad q=p^e,\qquad
          e\ge4,\quad q\equiv1\bmod4 .
$$
This is impossible. In particular all the indicated split cases for $p\ge5$ are excluded, and at $p=3$ the assertion includes every even $e\ge4$ with the stated intersection condition. There is no assumption of a complement to the kernel in $N_H(U)$.

## 1. Elementary operator geometry

The group $I$ is simple. For an elementary verification, it is doubly transitive by translations in a point stabilizer and the reversing matrix. Thus any nonidentity normal subgroup is transitive by primitivity, and $I$ modulo it is an image of the solvable point stabilizer. But translations are commutators with diagonal scalings and their conjugates generate by elementary elimination, so $I$ is perfect. Its centralizer in the full permutation group of the line is trivial because each point is the only fixed point of its stabilizer. Thus every nonidentity normal subgroup of $D$ contains $I$, by taking commutators with $I$.

The 2-part of $|I|=q(q-1)(q+1)/2$ equals that of $q-1$. A Sylow 2-subgroup is dihedral, including the four-group case. Indeed the diagonal square scalings of 2-power order form a cyclic group of order $(q-1)_2/2$, inverted by the reversing involution outside it. Every elementary subgroup of this Sylow has rank at most two. The field quotient is cyclic of order dividing $e$, hence
$$
                       h\le3,\qquad s\le\log_2(qe)<2\log_2 q .
$$

Every projective linear involution of $D$ lies in $I$, hence is split. Indeed a nonscalar determinant-one representative whose square is scalar has trace zero and square $-1$, with opposite eigenvalues in the field by $q\equiv1\bmod4$. It normalizes the full translation group at either eigenpoint and inverts it.

If a projective semilinear involution $t$ has nonidentity field image, write $q=q_0^2$ and $\theta:z\mapsto z^{q_0}$. In suitable linear coordinates $t$ is just $\theta$. In fact for a representative $B\theta$ we have $BB^\theta=\lambda 1$ with $\lambda^\theta=\lambda$. Scale $B$ to make this product one by surjectivity of the norm, from cyclicity of the field units. The resulting semilinear involution has a basis of fixed vectors. Every vector is the sum of its fixed and negative parts by odd characteristic, and multiplying a negative vector by a nonzero trace-zero scalar makes it fixed. Choose a linear basis from the spanning fixed vectors. This proves the assertion. In particular $t$ normalizes the translations at a fixed point, acting on them as $\theta$ in these coordinates.

These translation groups are elementary of rank $e$, giving test 3 of LS.

## 2. Displacement without splitting the odd kernel

Let $V$ be any binary module of $\widehat D$ with kernel of order prime to $p$. Fix an involution in $\Sigma$ and call its image in $D$ $t$. In the preimage of a $t$-invariant translation group choose a Sylow $p$-subgroup $P$ normalized by this particular involution, by oddness of the number of choices. Projection identifies $P$ with the translation group. Its normalizer maps onto the normalizer in $D$ by Sylow conjugacy in that same preimage. Hence it induces all square scalings on $P$.

After scalar extension $P$ has a nontrivial weight since its action is faithful. The orbit of this weight has at least $(q-1)/2$ members. Indeed every nonidentity square scaling acts without nonzero fixed weights because its difference from the identity is invertible on the additive field. In the linear case $t$ inverts the translations so fixes none of these weights. In the field case it fixes at most $q_0-1$ nonzero weights, since the fixed dimension of the dual involution agrees with the fixed dimension on $P$. Each exchanged pair gives at least one dimension of displacement. Thus the displacement at our involution is at least
$$
                (q-1)/4\quad\hbox{or}\quad (q_0-1)^2/4 ,
$$
respectively. If $q=81$ these are $20$ and $16$, respectively. We have $s\le6$ by the order formula and $h\le3$, so the first inequality in (1) of LS holds. Each elementary subgroup of rank at most two and positive rank costs at least $16>6\cdot2$, and one of rank three contains an inner involution by the cyclic field quotient, costing at least $20>6\cdot3$. This is the second inequality at $p=3$.

In the remaining range $q\ge625$ both lower bounds are at least $q/5$. This is greater than $32h$ and $3(p+1)$ by $q\ge625$ and $q\ge p^4$. Also $q/5>8\log_2 q$. Indeed if $2^a\le q<2^{a+1}$ then $a\ge9$ and $2^a>40(a+1)$ by induction. This proves test 1.

## 3. An odd sign for each elementary normal subgroup

We first record two divisibilities. For an odd integer $b\ge3$, the number $p^b-1$ has a prime divisor at least five. Indeed $(p^b-1)/(p-1)$ is odd and greater than $b$. Its 3-part divides $b$. If $p\not\equiv1\bmod3$ there is no factor three since $b$ is odd. Otherwise write $b=3^c b_0$ with $3\nmid b_0$. The first quotient for $b_0$ is prime to three and each subsequent cubing contributes a factor $x^2+x+1$ of 3-part exactly three, by $x\equiv1\bmod3$. This proves the assertion.

Also $q-1$ has a prime divisor at least five. For odd $e$ use the preceding paragraph. For $e=2b$ with $b$ odd use $p^b-1$ since $b\ge3$. For $b$ even use $p^b+1$, congruent to two modulo eight and not divisible by three. Finally if $p=3$ and $q=q_0^2$ then $q_0+1$ has a prime divisor at least five, since it exceeds four and is congruent to two or four modulo eight and prime to three.

Let $B\ne1$ be elementary normal in $\Sigma$ and put $B_0=B\cap I$. We construct a subgroup of $I$ of prime order $\ell\ge5$ normalized but not centralized by $B$.

* If $B_0$ has rank two, choose $1\ne z\in B_0$. Its two eigenpoints are preserved as a set by $B$. A second generator of $B_0$ exchanges them since the pointwise stabilizer in $I$ is a cyclic torus. This generator inverts the torus, so the required subgroup is its unique subgroup at a prime $\ell\ge5$ dividing $q-1$.
* If $B=B_0$ has rank one, choose any point exchanged with another by the involution. Again the torus fixing this pair pointwise in $I$ has order $(q-1)/2$ and is inverted by the involution.
* If $B_0=1$, $B$ is generated by a field involution in suitable coordinates. At $p\ge5$ use any order-$p$ translation with trace-zero parameter, inverted by the field involution. At $p=3$ use the torus on the points $0,\infty$ and take $\ell\ge5$ dividing $q_0+1$, since the field involution acts by the power $q_0$.
* Otherwise $B_0=\langle z\rangle$ has order two and $B$ has a field generator $t$ modulo $B_0$. If $t$ fixes the two eigenpoints of $z$, then at $p\ge5$ choose any eigenline for $t$ on the translations at one of them. It is inverted by $z$. At $p=3$ take the subgroup of order $\ell\ge5$ dividing $q_0+1$ in the torus of the pair. Indeed a field operator fixing both points acts on the torus by the power $q_0$ even with a diagonal adjustment.
* Suppose instead $t$ exchanges the eigenpoints. On the torus it acts by the power $-q_0$. If $b=e/2$ is odd, use the divisor $\ell\ge5$ of $p^b-1$ established above. If $b$ is even, $q_0\equiv1\bmod8$. Since $B_0$ is normal of order two in $\Sigma$, the Sylow group $\Sigma\cap I$ centralizes $z$, hence is in the pair stabilizer. Its intersection with the torus has order $(q-1)_2/2\ge8$. Take a generator $r$ there. Then the commutator of $r$ with $t$ is a power of $r$ with exponent of 2-part exactly two, so has order at least four. But it belongs to the elementary normal subgroup $B$, impossible.

The torus assertions follow in coordinates with the indicated pair at $0,\infty$. A semilinear transformation preserving the pair is a scaling or a scaling followed by inversion, composed with its field operation. Thus the stated actions on the scaling group hold regardless of the change of coordinates. This proves test 2 and completes SL by [LS](Layer.md).

## Bounds and scope

This calculation tests the stated projective realization of the section $D$ and the odd kernel of $\widehat D\to D$ directly. No identification of a general automorphism group is needed. Field elements and matrices are bounded by the line group table, the norm is evaluated by a field power, and the weight operations are the finite ones in [Verification](Verification.md). The odd exponents in the divisibility test are bounded by $e$, and the last comparison on 2-parts is an integer calculation. The result makes no assertion for the nonsplit involutions in a diagonal extension.
