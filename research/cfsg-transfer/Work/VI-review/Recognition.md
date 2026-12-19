# Integrated reading of Part VI, Chapters 27–31

## Scope and outcome

I reviewed the assembly at commit 381ed33ddafde66a22efba2ce460897e4464b24b. The five chapters establish the recognition and witness implication on the stated tables. I found no unresolved mathematical gap in the passage from the marked action through the exponent argument, the conjugacy, the independent construction of the fixed matrix group and the catalogue map. In particular the matrices are shown to give a second eligible input before recognition is used. The input for the comparison includes the full projective involution centralizer. The proof is not a uniqueness assertion for arbitrary doubly transitive actions with a group of order $q^3$ in a point stabilizer.

| Chapter | Text at the reviewed commit | Git blob |
|---|---|---|
| 27 | [Nine points and a field identity](../T03/01-thompson.tex) | a04b3696dc23cd3b4581fbec95c42876001ac7a4 |
| 28 | [Determining the Ree exponent](../T03/02-exponent.tex) | 81dfa0d534c841ac96480c6d21a8dd26b64c0472 |
| 29 | [Conjugacy of the two actions](../T03/03-conjugacy.tex) | 90a7de0a2e626df0d9ff4b2381fbd136eb7dc2c1 |
| 30 | [The seven-dimensional fixed group](../T04/01-model.tex) | 84def4b25c9a1cff244abec74cbc01d0588e0289 |
| 31 | [The catalogue maps](../T04/02-witness.tex) | 4c0071afcd7d291871f811c21d17196f80308660 |

I took Chapters 1–26 as the preceding implications and checked the substitutions into them, including which field and group labels they preserve. For the earlier centralizer comparison see also [the T01 review](../T02/Review-T01.md) and [the odd field elimination](../T02/05-orbit.tex). The Janko and low-rank inputs are used as already proved results here. This review does not repeat their separate proofs.

## 27. Entry, conjugation and the field relation

**Inputs.** The order and signed column in [VI.20](../T01/03-order.tex), the action, exact centralizers and vanishing in [VI.21](../T01/04-action.tex), and the law in [VI.22](../T01/05-law.tex) are all on the given simple group with full centralizer $\langle t\rangle\times\operatorname{PSL}_2(q)$ at $q>5$, after the field group has gone. They give the order $q^3(q-1)(q^3+1)$, faithful action with $B=U\rtimes T$, regular action of $U$ off infinity, cyclic ordered two-point group $T$ of order $q-1$, and $M=XZ$ in the full centralizer of each nonidentity translation. The correspondence $gB\mapsto gUg^{-1}$ intertwines the left actions. Every nonidentity three-element lies in some conjugate of $U$ and fixes exactly its point by regularity. The third-coordinate parameter is a genuine $3^j$ with $0<j<f$ and both gcd conditions in Definition 27.1. The multiplication and the three scalar weights agree term by term with the left conjugation convention of VI.22.

Write $q=3^f$, $f\ge3$ odd and $\sigma=3^j$. Then $(\sigma+1,q-1)=2$ by $(2j,f)=1$, and $q-1=2n$ with $n$ odd. Thus there is a unique positive even representative $e<q-1$ with $(1+\sigma)e\equiv2\bmod(q-1)$. The power $e$ has gcd two with $q-1$. This choice handles the negative sign when a translation parameter is written as $\pm r^{\sigma+1}$.

**The seven.** The order of three modulo seven is six, so $7\nmid q-1$ for odd $f$ and every element of order seven acts without fixed points. An order-three element in its centralizer would have a unique fixed point stabilized by it. If $7\mid q+1$, then $q^2-q+1$ is prime to seven and the nonsplit torus in the inner projective factor contains a full Sylow seven-subgroup. If $7\mid h=q^2-q+1$, put $q_0=3^{(f-1)/2}$ and $A,D=q+1\mp3q_0$. They are coprime and $AD=h$. The seven-part of the group order is in just one of them. I checked the complete support of the column against VI.20. The full seven-part divides both $h,qh$, both degrees $q^3+1,(q-1)h$ and exactly one of the two signed degrees $nq_0A,-nq_0D$. Thus the odd-element sums and VI.21 vanishing give $W_0(c)=-1$ and the surviving signed entries equal to one, also at $c^{-1}$. The count of factorizations has coefficient
$$
              \frac{|G|}{|C_G(t)|^2}=\frac{qh}{q^2-1}.
$$
The contribution from the surviving degree pair in the sum is $2n^2/\beta_\mp$, with the sign preserved in the denominator. With $1-1/q$ from the first two entries this gives $A$ for $7\mid A$ and $D$ for $7\mid D$. Both counts are positive. Thus the inverter exists without assuming a type for a Sylow seven-subgroup in this second case.

**The auxiliary action.** For the Sylow eight $P$, $P_L=P\cap L$ is a four, with $C_L(P_L)=P_L$ and $|N_L(P_L)|=12$. The action on the three nonidentity points has odd order since $P_L$ is Sylow, and contains a three-cycle by the prime-field subgroup. Abelian Sylow fusion supplies the seven-point transitivity, so $C_G(P)=P$ and $|N_G(P)|=168$. The Sylow seven count is one or eight. The chosen rotation $Y$ of order three therefore normalizes one such $J$, and does not centralize it since its permutation of seven points is nonidentity of order three. The $Y$-invariant coset of all inverters has size prime to three, giving a fixed inverter. Raising it to the odd part of its order gives an involution $v$ with the same properties, since all 2-elements have order at most two.

The projective point fixed by $Y$ is moved by $s\in P_L^\#$ because a projective point stabilizer here has odd order. Simultaneous conjugation by $L$ matches the ordered pair without changing $t$. Any two projective interchanges of the chosen points differ by a square multiplier, so the new $s$ also interchanges the marked points of the Sylow action. The argument may choose this interchange. It does not need equality to a preassigned element within the coset. Since $N_P(J)=1$, we have $v\ne t$. The full centralizer of $Y$ gives $vt\in M^\#$, hence $vtv=tvt$. The subgroup $P\cap vPv$ is $J$-invariant. Equality to $P$ would place $v$ in the odd normalizer of $J$ inside $N_G(P)$, so the intersection is trivial. For $A_0=PJ$, this gives $A_0\cap vA_0v=J$. Transport of the braid relation along $J$ puts $vpv$ in $A_0vA_0$ for every $p\in P^\#$. Since $v$ normalizes $J$, these products suffice for closure of the two double cosets. Their cardinality is $56+56^2/7=504$.

The nine-point action is faithful because the kernel inside the two-point group $J$ must centralize $P$. The regular action of $J$ on $P^\#$ gives the field of eight elements and the inverter acts as $b_0/x$. Thus the group lies in $\operatorname{PGL}_2(8)$ with the same order. The induced action of $Y$ fixes $0,1,\infty$ after making $t$ translation by one. It normalizes translations and multipliers, hence is a nonidentity field automorphism. The extension of the action is faithful because neither squaring nor fourth powering is a nonidentity projective transformation fixing all three points. Consequently the products on nine letters are group equalities upstairs.

**Normalization.** Changing coordinates by $D_w$ leaves the scalar action and the exponent unchanged. Inverting $Y$ if needed lets the second coordinate be made one since $-1$ is a nonsquare. The trace-zero label of $s$ on the nine points may then be chosen as $c$ with $c^3=c+1$. In the computed group of order 27 generated by $\eta,Y$, the unique Sylow three-subgroup of $G$ through $Y$ contains both. The inversion by $t$ and order nine give $\eta=(b,0,a)$ with $a\ne0$. Left conjugation by $Y$ subtracts $a$ in the first coordinate. Fourth powering on the nine-point field would give $-a=a^{\sigma+2}$, impossible since $a^{\sigma+1}$ is square. Squaring gives $a^{\sigma+1}=1$, so $D_{-1}$ suffices for the last adjustment. Thus $\eta^2=(1-b,0,-1)$ and $\eta^3=(1,0,0)$.

**Two decompositions.** In $sas=\omega(a)s\,p(a)\pi(a)$ the image of infinity determines $\omega(a)$ and the remaining stabilizer product is unique. Inversion makes the last term $\omega(a^{-1})^{-1}$. Replacing $a$ by $D_r a$ changes both outer factors by $D_{1/r}$ and multiplies the torus term by $[r]^2$. Applying this to $Y(1)$ and its inverse gives the negative reciprocal and $[c^e]$ in the root formula. In the product for $m(1)Y(d)$, the rightmost factor is $D_{d^{-e}}R(\zeta(x))Y(-1/d)$. Inversion and $D_{-1}$ give the second stated recurrence, where the left translation changes only the second coordinate. For the other product use $r=-z/y$. The scaled arguments on the two sides are $m(-u),m(u)$, since the first coordinate has odd weight $\sigma+2$ and the second even weight $\sigma+1$. Evaluating at infinity consequently gives $D_y F(-u)=\eta^2D_z F(u)$.

The determinant in Lemma 27.3 can vanish at a nonzero argument only when $x^2-1=\pm x$, since the gcd of the exponent and $q-1$ is two. The discriminant is $5=-1$ in the field. At zero the denominator is one. The prescribed three exceptional values follow by evaluating at $0,\pm1$ separately. Solving the two-by-two system gives the stated third coordinate. The formula has an even denominator as a function of the argument, so substituting it in the vector comparison and clearing that denominator gives the Thompson identity with the sign of $-y(u+1)^e$ as printed. For $yz=0$, bijectivity of the $(\sigma+2)$-power leaves exactly $(1,0),(0,-1)$, giving $u=-1,1$. No division by either of these values shifted by one is needed.

## 28. Exponent elimination

This chapter has an input strictly at field level. The five-variable polynomial, the shorter relations and both finite tests can be checked without a group model. I checked the points where a formal relation could be lost through division, a specialization could lower a degree, or a valid failure could be omitted from the finite list.

### The first polynomial

As $z$ varies, $y$ is unique by $(\sigma+2,q-1)=1$. The exceptional $z=-1$ is exactly the case $y=0$. Else $C_i=y_i^2y_{i+1}\ne0$, so all iterated denominators in $A_i,B_i$ are nonzero on the allowed tuples. Directly,
$$
 y_i=A_i/B_i,\quad u_i=N_i/A_i,\quad
 N_i=Z_iZ_{i+1} A_i-C_i B_i\quad(0\le i<3).
$$
Only the values $u_i$ for $i<3$ need polynomial representatives. The fourth equation is obtained by the automorphism on the given field identity. Its row $H_3$ uses only $Z_3,A_3,B_3$, so there is no missing fifth $Z$ variable.

For $u\notin\mathbf F_3$, the column entries in the four equations are nonzero. Consecutive columns have entrywise product $V_i^{\rm T}/A_i^4$, since $e(1+\sigma)\equiv2$. The entries of the product $V_i R_i$ all equal $p_iq_i s_i t_i$. Thus the two-row arrays denoted $E,O$ annihilate the second column and its entrywise reciprocal respectively. Eliminating the first two column entries by minors gives the two quadratics at $w=d_2/d_3$. The signs in the two identities for $d_1$ and its reciprocal cancel in their product. At no stage is $E_{01}$ or $O_{01}$ inverted. If the descending coefficient triples are $(a,b,c),(d,h,k)$, the common root implies
$$
 ak-cd=-(ah-bd)w,\qquad bk-ch=(ah-bd)w^2 .
$$
This proves the vanishing of $F$ even with both leading coefficients zero. The extra factors $N_i(N_i-A_i)(N_i+A_i)$ cover $u\in\mathbf F_3$ independently of this computation.

The degree bounds follow from $A_{i+1}=C_i B_i^2$, $B_{i+1}=A_i^2$, giving $1,3,7,15$ for $A_i$, $0,2,6,14$ for $B_i$ and $3,5,9$ for $N_i$. The two minor bounds are $3+15+36+20=74$ and $1+12+7+20=40$. Thus the quadratics have coefficient bound 114, $F$ has bound 456, and the nine additional factors have bound 51, totaling $D=507$. The first finite test below supplies actual nonvanishing of this formal $P$. None of the formal nonvanishing arguments uses the truth of the exponent conclusion.

### The eight iterates and the digit argument

Divide out the largest common power of $Y$ in the nonzero $P$. Its remaining constant coefficient in $Y$ is a nonzero polynomial. Four iterations give
$$
 y_4=\frac{C_3 C_1^4}{C_2^2 C_0^8}\,y^{16}.
$$
The shifted relation, after clearing the indicated denominator to the power $d=\deg_Y P_0$, has $Z$-degree at most $31D$ and $Y$-degree at most $16d$. For $d>0$, set $Z_4=-Z_3^{-2}$ in the formal Laurent ring. This annihilates $C_3$ and turns the shifted polynomial into a nonzero constant in $Y$. Indeed the constant coefficient of the shifted $P_0$ involves only $Z_4,Z_5,Z_6,Z_7$, so distinct powers of $Z_4$ become distinct Laurent powers of $Z_3$. The multiplier $(C_2^2 C_0^8)^d$ remains nonzero. The first polynomial retains its full $Y$-degree. This specialization need not arise from any actual iterate tuple.

At declared degrees $d_1,d_2$, the multiplication map $(a,b)\mapsto aP_1+bP_2$ uses $\deg a<d_2$, $\deg b<d_1$. A common root forces its determinant to vanish by evaluation. For coprime polynomials with one of full declared degree, its kernel is zero by divisibility in one variable. This remains valid even in the constant specialization above. Hence the formal determinant is nonzero. The $16d$ columns from the first polynomial and $d$ from the second bound its degree by $47D^2$. If $d=0$ use the first polynomial directly. Multiplying by $Z_0+1$ handles the single omitted field element, giving the bound $47\cdot507^2+1=12081304<3^{15}$.

The digit lemma uses blocks starting at $ij\bmod f$. Pairwise cyclic separation at least $b$ prevents both overlaps and wrapping, because one block begins at zero. Each individual exponent is below $3^b$ by the total degree bound. Distinct monomial exponent tuples therefore give distinct exponents after substitution, all at most $3^f-1$. This is strictly smaller than the number of roots required. For $f>7$ the first eight positions are distinct, and for $f<15$ their first two already give a distance at most 14. Thus the first relation has length $1\le\ell\le7$, signed offset of absolute value $1\le A\le14$. In a failure the target $(2,1,+1)$ is impossible, and when $\ell=2$ and $A$ is even, division by two is valid modulo the odd $f$. This leaves exactly $7\cdot14\cdot2-1-14=181$ triples.

### Shorter relations and the upper bound

Write $c=3^A$, $m=\max(3,\ell)$ and $\lambda=\lfloor m/\ell\rfloor$. Under $\ell j\equiv\delta A\bmod f$ the substituted $Z_i$ give the iterates of $z=w$ in the positive case and of $z=w^{c^\lambda}$ in the negative case. The subtraction $\lambda-\lfloor i/\ell\rfloor$ in the negative case is nonnegative for every required index. This power permutes the field and preserves the exceptional point $-1$. Starting with $R_0=1$ and applying $R_{i+1}=C_i/R_i^2$ gives $y_\ell=R_\ell y^{(-2)^\ell}$. Accordingly the powers in the two binomials are $c-(-2)^\ell$ and $1-c(-2)^\ell$. Neither is zero. Inversion for a negative exponent is justified on the nonexceptional points and before the independent specialization whenever the $C_i$ are all nonzero.

On substitution the first polynomial has $W$-degree at most $Dc^\lambda$. Keeping numerator and denominator without cancellation gives the degree bound $3(2^\ell-1)c^\lambda$ for each part of $R_\ell$, since each step doubles the previous bound and adds at most $3c^\lambda$. Clearing the binomial gives a $Y$-degree at most $2^\ell c+1$ and coefficient degrees at most $3(2^\ell-1)c^{\lambda+1}$. Hence the determinant after including $W_0+1$ has degree strictly less than $B=D2^{\ell+2}3^{A(\lambda+1)}+2$. At a passing specialization the binomial keeps its full degree. Thus the determinant with declared degree $D$ for the other polynomial remains a valid nonvanishing test even if its actual degree is much smaller.

The maxima of the least $b$ with $3^b>B$, over all $1\le A\le14$ before the exclusions, are $64,37,37,38,39,39,40$ for lengths one through seven. For a retained shortest relation, if $f\ge b$ the digit lemma supplies a strictly shorter $m'$ with signed offset $\delta'A'$ of absolute value less than $b$. This is impossible at length one. At a larger length the multiple $\ell\delta'A'-m'\delta A$ of $f$ cannot vanish. Otherwise $A'=m'A/\ell<A$ gives a shorter retained witness, possibly after one division by two. The target relation was already barred by the assumption of failure. So $f\le7\cdot39+6\cdot14=357$. This includes the degrees below $b$ and the degrees at most seven.

For a minimal failing divisor $d>1$ of $f$, the subfield is available as the roots of $X^{3^d}-X$ in the original field. Indeed $3^d-1$ divides $3^f-1$, and the multiplicative group is cyclic. These roots form a field by the Frobenius identities. The index $j\bmod d$ is nonzero and coprime to $d$, the second gcd condition descends, and the residue of $e$ is even and nonzero modulo $3^d-1$ since its product with $1+\sigma$ is two there. Taking positive representatives preserves all powers at zero. Each pair over the smaller field was tested in the larger one. This proves the stated proper-divisor filter and requires no assumption about a group over the smaller field.

### Finite checks and their interpretation

I inspected the independent [exponent calculation](../T04/review_exponent.py) and replayed it on [the witness list](../../HighRank/projective/ree/witnesses.json). The list has Git blob 122ab08d63a840510858843b369f707d98d83c62 and LF SHA-256 552fb0aecd07d4f694f78319fba94b59a66ee218313115aa5cd62885f3bf3b38. The script has Git blob 18b0d3af9c8e189f574e3391e6affb45b7e1e604. I also parsed the same JSON with duplicate dictionary keys rejected.

* In the first calculation the cycles of $X$ on the packed nonzero labels give all the units in each of the five fields, including the log of $-1$. The zero marker is separate. Writing $u=X^i,v=X^j$ gives $u+v=X^i(1+X^{j-i})$, which checks the addition via the stored logarithms. The polynomial in $Y$ is computed from the rows, using $N_i^3-N_i A_i^2$ for each triple of extra factors. The quadratic coefficients are recovered from values at $0,\pm1$. The middle coefficient is the value at $-1$ minus the value at $1$ because $-2=1$ in characteristic three. The four-row determinant is the resultant of the two quadratics. Repeated cubing and multiplication by $Y$ or $Y^2$ for the current digit compute $Y^\nu$ modulo this polynomial, and division gives the gcd. All 181 tests pass, including exactly $120,45,12,3,1$ rows at auxiliary degrees $3,4,5,6,7$. The actual degrees of $P$ range from 194 to 205. Thus the declared-degree argument is essential.
* For the second calculation a modulus $p_f$ of degree $f$ with $X^{3^f}=X$ modulo it divides the split square-free polynomial $X^{3^f}-X$. Even a reducible modulus therefore suffices. A nonzero remainder of degree less than $f$ cannot vanish on all its $f$ distinct roots. This argument applies to evaluation in the quotient ring without inverting a possibly nonunit field label. Only the integer $(3^j+2)$ is inverted modulo $3^f-1$. The power $e$ in this replay is obtained from the alternating sum of the $f$ Frobenius powers reduced cyclically modulo $f$. Its product with $1+\sigma$ is two modulo $3^f-1$, and adding $(3^f-1)/2$ if needed gives the even lift. Positive powers work equally at zero bases.
* The implementation represents convolution using two bytes per coefficient. The largest raw coefficient is at most $4f\le1428<65536$. Each byte may be reduced separately before addition since $256\equiv1\bmod3$. Before folding, each digit is reduced to at most two. A monomial of degree at least $f$ drops by at least $\lceil f/2\rceil$ on replacing $X^f$ by the given polynomial. Two simultaneous fold steps on coefficients of size two give size at most $2(1+5\cdot2)^2=242<256$, so no byte carries. Two steps suffice from degree $2f-2$. For cubing, two steps from $3f-3$ first bring the degree below $2f-1$, then a fresh digit reduction and two steps suffice. The final linear expression is $z(l-m)+y(m-r)+lr-m$, where $l,m,r$ are the $e$-powers of $u-1,u,u+1$. In particular $lr=(u^2-1)^e$.
* The second replay tests all proper divisors, integer coprimalities and the nearest-distance restriction. I separately enumerated **all signed first relations** and tested the shorter-relation necessity on each one. The short check below gives exactly the same 1,153 ordered pairs and 71 degrees. The largest degree is 337. Every wrong exponent gave a nonzero remainder, and all 71 controls using $j=(f+1)/2$ gave zero. The list and remainder digests are recorded at the end of this review.

Here is the separate enumeration in Python with no data dependencies. The ordered-list digest uses ASCII rows with one separating space and one line feed, in increasing order of $f$ then $j$.

~~~python
from hashlib import sha256
from itertools import product
from math import gcd

triples = set(product(range(1, 8), range(1, 15), (-1, 1))) - {(2, 1, 1)}
triples = {(l, a, s) for l, a, s in triples if l != 2 or a % 2}
assert len(triples) == 181

def width(l, a):
    bound = 507 * 2**(l+2) * 3**(a*(max(3, l)//l+1)) + 2
    b = 0
    while 3**b <= bound:
        b += 1
    return b

def viable(f, j):
    if gcd(j, f) != 1 or gcd(3**j+2, 3**f-1) != 1 or (2*j-1) % f == 0:
        return False
    if any((2*j-1) % d for d in range(2, f) if f % d == 0):
        return False
    if f <= 7:
        return True
    first = [(l, a) for l, a, sign in triples if (l*j-a*sign) % f == 0]
    for l, a in first:
        b = width(l, a)
        if f >= b and not any((i*j-h) % f == 0 for i in range(1, l)
                              for h in range(1-b, b) if h):
            return False
    return bool(first)

pairs = [(f, j) for f in range(3, 358, 2) for j in range(1, f) if viable(f, j)]
print(len(pairs), len({f for f, j in pairs}), max(f for f, j in pairs))
print(sha256("".join(f"{f} {j}\n" for f, j in pairs).encode("ascii")).hexdigest())
~~~

The output was 1153, 71, 337 and the same ordered-pair digest as in the replay below. For $f\le7$ this enumeration skips the distance tests. At larger $f$ an even distance at length two is handled by its length-one replacement. Testing the prescribed exponent in this enumeration rejects it at the failure premise itself. The substantive positive and negative field controls are separate from this list test.

I also repeated the obstruction test with the field input shifted from $X$ to $X+1$ for every retained pair and every positive control. This uses the same quotient arithmetic and the independently enumerated pairs above. For every root $\alpha$ of a supplied modulus, $\alpha+1$ is still a legitimate choice of the field parameter $z$. It is not required to be a root of that modulus. A nonzero residue now means the identity fails at at least one such shifted value. The following continuation of the enumeration runs from the transfer root.

~~~python
import json
from pathlib import Path
from Work.T04.review_exponent import Ternary

moduli = json.loads(Path("HighRank/projective/ree/witnesses.json")
                    .read_text(encoding="utf-8"))["moduli"]
rings = {int(f): Ternary(int(f), {int(i): c for i,c in a.items()})
         for f,a in moduli.items()}
for f, R in rings.items():
    assert R.passes()
    R.z = R.add(R.z, R.one)
    assert R.passes() and not any(R.obstruction((f+1)//2)[-1])
out = [rings[f].obstruction(j)[-1] for f,j in pairs]
print("zeros", [p for p,v in zip(pairs,out) if not any(v)])
print("X+1 digest", sha256(b"".join(out)).hexdigest())
~~~

The zero list was empty and the shifted remainder SHA-256 was afa2dadab6be2c016319c100a920218ad850ac6dbbe23ab4ba8827282d5d2526. Thus all 1,153 failures were also detected at shifted inputs and all 71 controls at the required exponent still gave zero.

All finite bounds here apply to ordinary coefficient lists and finite fields in the interpretation of [I.1.4](../../OddOrder/01-arithmetic.tex#L180). The unspecialized determinants have absolute, albeit large, bounds from the degree and column counts. The largest substituted binomial exponent is at most $2^7 3^{14}+1$. Univariate polynomial division drops degree at each subtraction. In the second test the bit lengths of the power exponents are bounded by $2\cdot357+2$. Subfield selection uses actual divisors in a finite list, and the only variable-size digit argument uses exponents at most $3^f-1$ in the separated case. Thus the uniform argument does not depend on a runtime assertion or an unbounded search for new witnesses.

## 29. Conjugacy from the common coordinates

After VI.28 both groups have $\sigma=3^{(f+1)/2}$, so $\sigma^2=3q$ as integers, $e=\sigma-1$ and $e(\sigma+2)\equiv\sigma+1\bmod(q-1)$. Identifying fields by sending a multiplicative generator to a root of its minimal polynomial is justified because that polynomial divides $X^q-X$. The resulting homomorphism is injective and both fields have the same finite size. It preserves all the Frobenius and scalar powers. The law, left translations and scalar actions therefore coincide after the coordinate choices of VI.27. In particular the two chosen interchanges act identically on the second axis extended by infinity.

**Agreement on $M$.** The second-coordinate difference satisfies a homogeneous pair of recurrences with factor $(x-1)^2$ in the second one. Applying them at $x$ and $-1/x$ gives the determinant factor $((x-1)(1+1/x))^2-1$. Its possible zeros outside $0,\pm1$ would again solve $x^2-1=\pm x$. At the three exceptional inputs the base products give equality of the second coordinates. Consequently all mixed terms in the first coordinate difference cancel. The initial differences $-\delta,-\delta,0$ at $1,0,-1$ use $\eta^8 Y^2=(1-b,-1,-1)$. The exponent in its second recurrence is $e(\sigma+2)\equiv\sigma+1$, with gcd two. Thus Lemma 27.3 yields the claimed $L_1=\delta Q_{\sigma+1}$.

If $\delta\ne0$, multiplying the difference of the first-coordinate vector equations by the denominator of $Q_{\sigma+1}$ gives
$$
 (V_0-1)(u-1)^{\sigma+1}-V_0(u+1)^{\sigma+1}+(u^2-1)^{\sigma+1}=0 .
$$
For $z\ne0,-1$, $V_0=1+z^{\sigma+2}$ is nonzero, and $(2-\sigma)(2+\sigma)\equiv1\bmod(q-1)$. Hence $y=V_0^{2-\sigma}$ and $y^{\sigma+1}=V_0^{\sigma-1}$. This gives $u=(z^{\sigma+1}-1)/V_0$ and $u^\sigma=(z^{\sigma+3}-1)/V_0^\sigma$. With independent $z,w$ and then $w=z^\sigma$, the cleared polynomial has coefficient one at $wz^2$ because both plus terms contain $w$ and the two minus terms have constant one. Its bidegree bound $8,12$ in $w,z$ leaves distinct exponents on substitution since $\sigma\ge27$ for $f\ge5$. Also $8\sigma+12<q-2$ since $q\ge9\sigma$. At $f=3$ the replay instead finds $z^2+1\ne0$ in the cubic with $z^3=z+1$. Thus $\delta=0$. Covariance by the scalars, using the bijective $(\sigma+2)$-power, now gives full agreement on $M$ and infinity.

**Orbit and incidence arguments.** With $\Omega_0=X\cup\{\infty\}$ and $\mathcal A=M-X$, the group $XT$ acts transitively on $\mathcal A$ by its first-coordinate multipliers and second-axis translations. The projective decomposition gives $H=XT\cup XsXT$. The equation for $sY(c)s$ therefore proves agreement on the common orbit $\Omega_1=\mathcal A\cup Xs(\mathcal A)$. The $2$-part of any point stabilizer in $H$ is at most two by the ambient stabilizer order. An element of order three in $H$ commutes with $t$ and would place its unique fixed point in $\Omega_0$. Any other odd prime in a stabilizer divides $q-1$, and its full part in $|H|$ occurs in $V$. A nonidentity element of $V$ acts freely on the three nonzero coordinate axes by the weight gcds and $V\cap\langle t\rangle=1$. Hence it fixes just the two marked points, and its $H$-conjugates only fix points of $\Omega_0$.

Now $p=\eta^5Y=Y\eta^2$ is a point of $\Omega_1$ fixed by $s$ by the third product on nine letters. Its stabilizer in $H$ has exactly order two. Thus $|\Omega_1|=|\Omega_2|=(q^3-q)/2$. The $C_H(s)$-orbit of $p$ contains at least $q+1$ fixed points, exhausting the line of $s$. For $w=Y\eta=\eta^7Y$, multiplying the fourth product by $t$ on the left gives $ts\,w\,s=w\,s\,t\eta^6$. Evaluating at infinity gives the point $w$ fixed by $ts$. Also $t\eta^6$ fixes $m(x)^{-1}=(-1,-x,0)$, giving the other $q$ points $w\,\omega(m(x)^{-1})$. These are distinct and different from $w$ because the arguments are distinct nonidentity elements and $s$ interchanges infinity and zero. This establishes the line of $ts$ without assuming agreement on $\Omega_2$.

The cyclic two-point stabilizer gives one and only one involution fixing any given pair. The three $B$-orbits of involutions have lengths $q^2,|B|/2,|B|/2$. A conjugator in $B$ from $s$ to $ts$ would fix zero as well and make $t$ a square in $T$, impossible since $q-1$ has 2-part two. The sum of these lengths is $q^2(q^2-q+1)=[G:H]$. Thus every involution line is a translate by the common $B$ of one of the three determined lines. Of the $q^2$ lines through an unknown point, fewer than $q(q+1)/2$ can have fewer than two known points. At least two distinct lines therefore have determined image lines. These images have a unique common point, since the two are distinct lines through the sought image. This proves the equality of the exchanges everywhere.

The generation by $B,s$ follows using the coset representatives $1$ and $us$ for $u\in U$. The two permutation images are equal after the coordinate identifications. Faithfulness then gives a unique image label for each group element. This last implication requires the full permutation images and does not rely merely on equality of the incidence structures.

**Additional explicit coordinates.** I checked Proposition 29.2 as a separate consequence. The triangular change $\Phi$ is invertible, and its third product coordinate has mixed part $yz'-zy'-z^{\sigma+1}z'-z(z')^{\sigma+1}$, consistent with the term $-p^{\sigma+1}p'$ in the changed law. The claimed trial function has all three prescribed values at $1,0,-1$. The multipliers of $D_{d^{-e}}$ are $d/(W-1),d^{-2},1/(d(W-1))$ for $d=x-1,W=x^\sigma$. Substitution gives both recurrences. In the last vector comparison $c=V_0^{\sigma-1}$ gives $c u^\sigma=(z^2 a-1)/V_0=z(1+u)-1$. Reversing the pair as $(-z,-y)$ gives $a u^\sigma=y(1-u)+1$. These identities match all three coordinates. The uniqueness proof used just the earlier initial values, recurrences and vector identity, so this substitution identifies $b=0$ and the explicit restriction without assuming any prior matrix realization.

## 30. Identification of the indexed fixed group

**Which matrices.** I compared the [pinned catalogue, seven-dimensional row](../../../../releases/cfsg-v2.0.0/cfsg.tex#L4260-L4349) with [the coefficient file](../../B4/data/half-certificate.json) and the signed matrices in VI.30. The former has Git blob 6311a9ddc06b9867b034c2b12fb5ad503ca5a1cc and the latter ebd50206e943913a1fd7daeb019bde6ab2a5c7ae with LF SHA-256 95a23847d17ec0a7e354429c29de481523b7df120baf4f2513c40bc1ff0ec7d0. The model has the prescribed characteristic three, odd $f=2a+1\ge3$, standard torus, signed letters and graph projection. All labels in this paragraph are zero-based. Reversal conjugates both positive letters to the stated negative letters. The antidiagonal $(1,-1,1,1,1,-1,1)$ is fixed. The short node has natural blocks $01,56$ and a symmetric square on $234$ in the $X^2,2XY,Y^2$ basis. The long node has natural blocks $12,45$. Thus both pairs really give copies of $\operatorname{SL}_2(k)$, with the reported signs on the interchanges. Multiplying the two coroot diagonals gives the stated torus.

The fourteen pivot pairs in $W$ are distinct and no added partner occurs in their list. On $W$, projection coordinate number three uses $15-06$ and the lift $15+24$. The other six lifts are $01,02,14,25,46,56$. Thus the action by $gAg^\top$ reads exactly the specified minors, including the exceptional subtraction. I checked the changes in VI.30 and the replay of the four signed charts as **coefficient identities**. Testing the values just on the three prime-field labels would identify $c$ with $c^3$ and lose the direction of the exceptional map. Here $PD(x_s(c))=x_l(c^3)P$ and $PD(x_l(c))=x_s(c)P$ hold on the full domain, with the two negative cases by reversal inducing $-J$. In particular one may use the quotient action for arbitrary words without assuming any graph identity for untested matrices.

**Word equations and flags.** In the determinant-one isometry group preserving $W$, for a line $kz$ the subspace defined by $z\wedge v\in W$ is equivariant because the wedge action preserves $W$ onto itself. This gives the stated two three-spaces at $e_0,e_6$, including the obstruction to a lone $06$ coefficient. In an upper triangular matrix the equal coefficients at $03,12$ in the transform of $03+12$ force $d_0=d_1d_2$. The inverse pairing and determinant already fix the other four diagonal entries. In the unitriangular part the six pivot entries $01,12,02,03,04,05$ are triangular in the parameters ordered by increasing gap. The two at gap one are independent. Every product of at least two off-diagonal entries uses strictly smaller gaps than their total, so the pivot test gives uniqueness in any fixed order, once existence in one order and the count $q^6$ are known. After clearing, isotropy for the inverse form removes $06$ since two is invertible. The form forces the last basis vector to be fixed too. The two three-spaces and the common perpendicular give the planes on $12,45$. The first plane is fixed pointwise since its shear was cleared, the second by duality, and the remaining line by unitriangularity.

For any first column, its last nonzero index $r$ cannot be three by isotropy. The eighteen linear supports omit exactly the opposite pairs $06,15,24$. A shear at $ir$ has gap $r-i$, so each of its linear entries in a row $j>i$ uses a column $j+(r-i)>r$. Its quadratic terms have twice the gap, so those in rows $j\ge i$ also miss the support of the column being reduced. This proves that descending elimination preserves the entries already cleared and gives independent nonzero changes in the required rows. The omitted opposite coordinate vanishes at the end by the form. The signed words give all six possible final positions. Right multiplication by $n_l$ permits the choice $\pi(1)<\pi(2)$, which also gives $\pi(4)<\pi(5)$ by opposition. It follows that $k_r x_l(c)k_r^{-1}$ stays upper triangular. Once the first line is fixed, its associated three-space is fixed. The elimination on $12$ and, when necessary, the interchange $n_l^{-1}$ complete that flag. Perpendicular spaces complete the full flag. The ranks on last rows and first columns distinguish all twelve cosets, since mixed successive differences recover the permutation entries.

In particular the reduction proves generation on these field points before the equation test is used. For the implication from the [defining word algorithm](../../../../releases/cfsg-v2.0.0/cfsg.tex#L2168-L2190) to these matrix tests, the determinant, form and fourteen transformed pivot reconstructions are identities on the formal word. Hence they lie in its substitution kernel. Conversely, at termination every generator in that kernel vanishes on the word with any one further letter appended with independent parameters. This property extends by ideal operations to a given kernel member. Expanding in the appended parameters puts each resulting coefficient back in the kernel by independence of the indeterminates. Repeating along a supplied word backwards and specializing the defining word to identity proves vanishing on that supplied word. Laurent parameters are invertible and the determinant reciprocal is one. This proves both inclusions on the required $k$-points and avoids an extra assumption about solutions of the defining ideal.

**Fixed points.** Generation proves that the quotient action $\tau$ takes values in the same group and its square is entrywise cubing. This proves bijectivity on the finite group. Consequently $F=\tau^{2a+1}$ has square identity there. Its fixed condition is precisely $\tau(g)=g^{[\sigma]}$ for $\sigma=3^{a+1}$, since $\theta=3^a$ is inverse to $\sigma$ as a field power. The conjugating signed words show the same parameter exchanges $(\sigma,\theta)$ on each of $(s,l),(\alpha,\beta),(\gamma,\delta)$. The first tail in the upper unitriangular group is the vanishing of the first superdiagonal. The last tail is the intersection of vanishing of the first two superdiagonals with its $F$-image, since the respective retained lists are $\beta,\gamma,\delta$ and $\alpha,\delta,\gamma$. Here the last two commute by the sum of their gaps, and the independence in any fixed order justifies the intersection. These descriptions give normality. In the middle layer the two linear products in either order equal $E_{06}$ and the mixed products involving the quadratic part vanish. Hence both lower layers really are additive pairs. Each fixed coset has an odd number of elements under an involution, giving the required fixed representative even when the whole group is nonabelian.

This yields three layers of size $q$ with multipliers $c^{2-\sigma},c^{\sigma-1},c$. In the dihedral group the swap inverts the rotation and interchanges the parity classes of reflections. Its only fixed labels are the identity and the half turn. The half turn has representative $w e_i=(-1)^i e_{6-i}$, fixed and inverting the torus. Uniqueness in the long cell follows from the lower unitriangular intersection with the upper triangular group being trivial. Thus each factor in that cell is fixed separately, giving the two cells and the asserted order $q^3(q-1)(1+q^3)$.

**Centralizer and simplicity.** The signs of $t=d(-1)$ are $-,+,-$ on the three pairs, also before taking $F$-fixed points. Its fixed subgroup in $U$ is exactly $x_\alpha(v)x_\beta(v^\sigma)$. Uniqueness of cell coordinates gives $|C_H(t)|=q(q-1)(1+q)$. The two conjugate copies $A_\alpha,A_\beta$ commute on the four-dimensional array with rows $(e_0,e_4),(-e_2,e_6)$ by the column and row actions. Both opposing shears are needed here, and the sign at $-e_2$ gives the correct lower arrows as well. On the complementary three-space the second copy is trivial. The centers coincide with $\langle t\rangle$ and commutation makes this their whole intersection. Since $F$ exchanges the copies, $a\mapsto aF(a)$ is a homomorphism into the desired centralizer. Either $aF(a)=1$ or $aF(a)=t$ forces $a$ into the common center, where the value is always one. Therefore the image is the projective group, misses $t$ and by the count gives the full direct product with $\langle t\rangle$.

The diagonal commutators cover both shears since $q>3$, proving nonsolubility. At $q\equiv3\bmod8$, the projective factor has two-part four, while $H$ has two-part eight. An element of order four in the factor would lift to order eight, since the only involution upstairs is $-1$. Distinct reciprocal eigenvalues of order eight would be fixed or swapped by Frobenius, contrary to $8\nmid q\pm1$. This proves the projective four is elementary abelian and the adjoining eight is Sylow.

The three torus multipliers have exponent gcds $1,2,1$ with $q-1$ by $\sigma^2=3q$. Each is nontrivial somewhere for the allowed fields. Commutators therefore cover each layer from the bottom up, giving $U\le H'$. For the two specific products $u,v$ in VI.30, the entries at $60$ of $wuw,wuvw$ are $1,-1$ as computed from the stated row and column. Both products lie in $H'$ by normality. The entry at $60$ in $UwUd(c)$ reads exactly $c$, so deleting both unipotents modulo $H'$ gives $w,wt\in H'$. Together with torus inversion this gives $T^2\langle t\rangle=T\le H'$ because $q-1$ has two-part two. This proves perfectness. In the coset action the kernel lies in $T$ and centralizes $U$ by regularity away from the fixed point. The first multiplier is faithful. The action is doubly transitive, so every nonidentity normal subgroup is transitive, making the quotient an image of the soluble $B$. Perfectness excludes any nontrivial such quotient. This proof of simplicity is independent of VI.27–29.

**Direct coordinate check and bounds.** In the split order, $z,A,C$ distinguish fixed elements by successive comparisons in the three paired layers. The formulas $y=u_{02}+z^{\sigma+1}$ and $x=-u_{03}-yz$ are triangular and invertible with $z=u_{01}$. Multiplying the two displayed rows gives the mixed term $z^\sigma z'-z(z')^\sigma$ in the second coordinate and the four mixed terms of VI.22 in the first. With $v=c^{2-\sigma}$ one has $v^{\sigma+1}=c^{\sigma-1}$ and $v^{\sigma+2}=c$. The two signed projective interchanges multiply to $w$, and its translations have projective parameter $-r$. The last coordinate of $w m(r)e_6$ is $1+r^{\sigma+1}\ne0$. Reading $(-u_{56},u_{46},u_{36})$ after normalization yields precisely the formula in Proposition 29.2, with consistent sign and field power. This computation checks compatibility independently of the group-level recognition.

At most $q^{49}$ matrices are needed. The defining word uses at most 50 extensions by its number of coordinates. For the reverse equation implication a supplied word can be shortened by deleting between equal prefix products, so a length bound $q^{49}$ suffices. Recursion on that length computes the individual coefficient tests of kernel membership by substitution. The only splitting field in the two-part test is at most quadratic. All group and action operations use bounded lists on these carriers.

## 31. Witness transport and the two conclusions

**Two marked groups.** The first hypothesis is an actual full direct product centralizer with $q=3^f$, $f\ge3$ odd. On both tables its two-part and nonsolubility are supplied by the projective calculation in VI.30. [Lemma VI.2.2 and the ensuing fusion argument](../../Abelian/02-eight.tex) give a Sylow eight in each whole group and one class of involutions. The independently proved simplicity and centralizer of the model therefore suffice for applying VI.20–22 to it, using the marked factor $A_\alpha/\langle t\rangle$. These results use trivial field image. They do not yet require a determined exponent. The common field identification transports the power actions and the projective points. The two inputs can use their own law coordinates and their own admissible interchanges in VI.27. The comparison has no assumption that the particular row coordinates of VI.30 were forced by VI.22.

For the two faithful left actions, the point bijection $\pi$ produced by VI.29 makes $\pi\rho_G(G)\pi^{-1}=\rho_H(H)$. Thus for each label $x$ in the input there is exactly one label $\psi(x)$ with $\rho_H(\psi(x))=\pi\rho_G(x)\pi^{-1}$. Multiplying these equations for $x,y$ gives the product equation in the stated order. Equality of images gives surjectivity, and faithfulness gives injectivity. This constructs an ordinary table isomorphism even if the coordinate choices involved conjugating a marked projective pair along the way.

**Actual target.** The [indexed carrier](../../../../releases/cfsg-v2.0.0/cfsg.tex#L4126-L4137) first takes the derived group and then divides by its own center. Since $H'=H$ and $Z(H')=1$, $x\mapsto\psi(x)Z(H')$ gives precisely a label in that computed quotient. Least representatives, identity first and using the same enumeration in the product test prevent a hidden change of numbering. The [four-tag specification](../../../../releases/cfsg-v2.0.0/cfsg.tex#L446-L495) gives tag two with index $(14,0,3,f)$, including zero in the unused rank slot. Here $a=(f-1)/2\ge1$ and $q\le n$ by the order. The point search uses at most $(q^3+1)^{q^3+1}$ lists. Once the isomorphism is proved the label search can instead use $n^n$. In each case success has been proved for the specified row.

**Generality of the local theorem.** [The local hypothesis](../../Abelian/01-reduction.tex) allows an odd kernel. Starting with the assumed Sylow eight of the nonsoluble centralizer, VI.2.2 gives a Sylow eight of the whole simple group. The central involution belongs to that eight. Hence the nonsoluble case of VI.1.3 applies on this table. Its order-21 action is transitive on the seven nonzero points. This removes the odd kernel and yields the marked shape at the original involution. For $q>5$ the characteristic theorem and VI.26 remove all field images, including the previous exceptional image at $q=27$. The comparison above now applies. At $q=5$ the field image is trivial and [VI.16](../../Abelian/16-janko.tex) applies with the actual centralizer bound $b=2\cdot5(25-1)/2=120$. The finite matrix example there and the models of VI.30 give occurrence independently of the existence of a recognition input.

**Exhaustion and labels.** For the [global assertion](../../Abelian/01-reduction.tex), rank at least two and elementary abelianness are established before recognition. At rank two the odd $q$ has $q\equiv3,5\bmod8$. Thus $q=9$ is excluded and $q=5$ uses the alternating entry with tag one and index five. All other odd parameters use tag two, $(0,1,p,f)$. At rank $d\ge3$ with soluble centralizers the parameter $2^d\ge8$ misses both exceptional values, giving $(0,1,2,d)$. [Theorem III.15.5](../../RankTwo/15-indices.tex) supplies these lists in dimension two. In the remaining case $d=3$ the nonsoluble centralizer contains the chosen Sylow group after conjugacy since that group is abelian. The local theorem above gives the two remaining possibilities, including tag three, zero-based index five, for $J_1$ of order $175560$.

For tags one and two one composes the witness list with the input relabelling. For the sporadic tag write $\lambda$ for the full map from original input to the fixed matrix table. Pull each generator image back by $\lambda^{-1}$. At $x$ use the word and all four signed transition derivations stored at $\lambda(x)$. Multiplicativity of $\lambda$ gives exactly the new signed endpoints, with the empty word at identity. No edits of the words, signs or derivation moves are required. [V.1.5–6](../../Double/01-transfer.tex) provide the bounded-centralizer transfer and the fixed finite presentations argument used in VI.16. The only word derivations used are those on the one fixed finite table.

The original arithmetic table has zero identity already, so the $n^2$ tested cells are unchanged. Variable lists use remainder triples, fixed tuples use the prescribed right-nested pairing, and the accepting computations have the traces supplied by [I.1.2 and I.1.4](../../OddOrder/01-arithmetic.tex) and [IV.22.4](../../FinalRank/22-catalogue.tex). Thus the witness is for the actual input code. The induction in the preceding reduction concerns bounded section data. No catalogue assertion about all smaller simple sections is used in these two concluding implications.

## Replay record

I ran the three standard-library scripts from the transfer root under CPython 3.12.16 with assertions enabled. The [nine-point and cubic checks](../T03/local_checks.py) have blob a5e0a75c56a482d98cace08e90f820e2c2ba4c65 and the [matrix checks](../T04/check.py) have blob 41bd72aacb2c6babe02b4a2bf5a08c956707249a. The exponent replay and its input are identified under VI.28 above. The first two runs check the small cardinalities, the finite coincidences and the formal coefficients of the unbounded matrix identities. The third checks the finite part of the exponent proof.

~~~text
python -B -X utf8 Work/T03/local_checks.py
python -B -X utf8 Work/T04/check.py
python -B -X utf8 Work/T04/review_exponent.py
~~~

The observed output, with a file heading before each run, was

~~~text
Work/T03/local_checks.py
product 1 418265073
product 2 658207413
product 3 736052184
product 4 845120367
nine-point checks OK
degree 3, j 1 failures 24 at X (y,u,e,T) (24, 11, 20, 19)
degree 3, j 2 failures 0 at X (y,u,e,T) (21, 13, 8, 0)
degree 3, coordinate check (y,u,V,A,B,R) (21, 13, 23, 3, 13, 10)
three negative tests OK
Work/T04/check.py
G2 F3 signed charts 4, basis pairs 14, degrees 0..6, lifts 7
form, graph, change table, reversal, quotient PASS
dihedral permutations 12, fixed 2, positive letters 6, nonopposite entries 18
commuting factors, tensor block, common involution, pivots 1 -1 PASS
upper coordinates and exchange column, formal coefficients PASS
negative controls 9 PASS
Work/T04/review_exponent.py
P1 specializations 181 by k [120, 45, 12, 3, 1]
P1 surviving degrees [(194, 1), (195, 1), (199, 1), (200, 8), (201, 7), (203, 9), (204, 9), (205, 145)]
P2 degrees 71 largest 337 candidates 1153
P2 candidate SHA256 25c50f37a3d06614bd7f948de4341001047a890e467c4820fa530e9ad91d0d2b
P2 remainders SHA256 48fe91560b408beab6388a72c830fcc44463201076cfdff27a7b30bf7a75af6d
zero controls 71 at the prescribed exponent
P1 and P2 OK
~~~

No change to VI.27–31 is needed from this reading. The chapter arguments and finite replays are a mathematical verification of the transfer at the specified revision. This review does not certify a machine-checked derivation of the entire transfer.
