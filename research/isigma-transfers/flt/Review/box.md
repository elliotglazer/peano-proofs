# From an explicit radical cutoff to one arithmetic proof of Fermat's Last Theorem

## 1. Claim and versions

The argument under review is [§§8.2–8.3](../F.tex#L2321-L2445), in particular [F-A15](../F-record.md#L48), with the [two statements in §1](../F.tex#L1-L46). **Given the first-order proof of Theorem 1.2, these steps give a single $I\Sigma_1$ proof of Theorem 1.1.** The descents and the reduction work for arbitrary elements of a model. For the remaining standard bounds, §5 below gives a direct generator even in Robinson arithmetic for a particular universal formulation using computation records. Equivalence of this formulation with the power notation, and the preceding uniform reduction, are proved in $I\Sigma_1$. The analytic argument and the conservation proof producing Theorem 1.2 are separate inputs to this check.

The following SHA-256 values identify the texts considered. Line numbers refer to this version. The public revision is [6edd00c8bd8b5f804e899241593ad09293353378](https://github.com/elliotglazer/peano-proofs/tree/6edd00c8bd8b5f804e899241593ad09293353378).

| Text | SHA-256 |
|---|---|
| [Assembly](../flt.tex) | `d69446654f1879d80b3c1335346572bcfeeecacc0592678a5d8127784165b0ca` |
| [Original argument F](../F.tex) | `7869596fc3f80f80b488067f0109975605633a54a72f1da7e7b643ab97ea51f7` |
| [F with line 2339 corrected](../F.tex#L2339) | `d0ca211781e709035d00130e162b37231fc7a6320cd03b81acee3ad0236b6ce0` |
| [References](../F-bib.tex) | `5bc7d62b3090ddac1f0a2740cbeb87b40436aedcc094c203ed8d67c8a96e0c3e` |
| [Application record](../F-record.md) | `8f0d701c8e7f2344fc17fd80971b1345d6c12b3ad7935a00ffde16d69bbb8fdb` |
| [Development notes](../F-notes.md) | `c61a35b1f7b2b0624dfc9f082b9bf150add11e1f610823cd6cb0b4ece399d40f` |
| [Initial assessment](../FEASIBILITY.md) | `9eed3231f016fe2672c3dd9acd89d714cf5ab53099f462ca2efc0c6f24c08349` |
| [P, earlier PA treatment, v1.26.0](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.26.0/flt.tex) | `cc3de54c38aea0e7c11d7a7f7925343125bb972f0ac599acd2b5be025dba8c46` |
| [A, earlier cutoff, v1.28.0](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/abc4.tex#L204-L227) | `400e234a3984c40bd892b814810b85e19398d6308820e008369d948603ea906e` |
| [Earlier descent checks](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/flt/checks/small.md) | `e23f5efc1dc45de64ddcb09bf17a721f822cfb73e67815a4e47614491c4bda82` |
| [Earlier source and finite proof checks](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/flt/checks/wiles.md) | `6356adc324fd4aa31c6047c43a9d6a860d128d00d71ef584743973ba3c6751b8` |

## 2. Number language and bounds on induction

Use classical first-order logic with equality, $0,S,+,\cdot$, numerals $\bar n=S^n0$, $u\le v$ given by $\exists w\,(u+w=v)$, and $u<v$ by $Su\le v$. Use the usual bounded-quantifier notation of $I\Sigma_1$. This is the language of [P §2](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.26.0/flt.tex#L145-L241). The transfer of its finite recursions uses [F §1.1](../F.tex#L48-L67) and [§8.1](../F.tex#L2207-L2224). Here are details for precisely the records needed below.

Put $m_i(d)=1+(i+1)d$ and write
$$
 B(C,d,i,v)\ \equiv\
 v\le C\ \land\ v<m_i(d)\ \land\
 \exists q\le C\ (C=q m_i(d)+v).
$$
Use $E(a,n,t)$ for existence of $C,d$ with $d>0$ and
$$
\begin{aligned}
 &B(C,d,0,1)\ \land\ B(C,d,n,t),\\
 &\forall i<n\ \forall v\le C\
    (B(C,d,i,v)\ \longrightarrow\ B(C,d,Si,v\cdot a)),\\
 &\forall v\le C\ (B(C,d,n,v)\ \longrightarrow\ v=t).
\end{aligned}
$$
Take the conjunction of these lines. The last clause records the uniqueness of the final entry explicitly. It is redundant in $I\Sigma_1$ and useful in §5. The formula is $\Sigma_1$. Division with remainder by a positive integer follows by bounded induction on the dividend, increasing or resetting the remainder. Uniqueness follows by order and distributivity. Thus the read operation is total even without a valid power record.

For clarity one can establish recoding before using arbitrary list operations. The prime divisor rule for positive integers needs only the following bounded argument. For coprime $u,m$ with $m>1$, take the least positive residue $r$ among $ku\bmod m$ for $k<m$. It exists since $m\nmid u$. Dividing $u$ and $m$ by $r$ gives remainders which are again residues of multiples of $u$ modulo $m$, by reducing the signed coefficient modulo $m$. Hence both remainders vanish. Thus $r=1$, giving an inverse and the prime divisor rule. A least divisor above one gives a prime divisor of each integer above one.

For a list of $\ell$ entries with a known bound, choose $d$ larger than the entries and divisible by $1,\ldots,\ell$. Existence through each prefix is $\Sigma_1$ induction with one positive multiple as witness, starting above the bound and multiplying by the next index. The $m_i(d)$ for $i<\ell$ are pairwise coprime. A common prime at $i<j$ would divide $(j-i)d$ yet be prime to $d$, impossible since $j-i\mid d$. Carry a simultaneous solution $C$ for each prefix and a positive multiple $M$ of the used moduli coprime to every unused one. Start at $0,1$. Add $kM$ to $C$, with $k$ obtained modulo the next modulus using the inverse of $M$, then multiply $M$ by that modulus. The assertion that such $C,M$ exist has bounded matrix when copying an older record and appending one value. The old entries are bounded by the old code. This gives the needed extension rule by $\Sigma_1$ induction.

It follows by induction on existence of a completed prefix that $E$ is total, starting at one and appending $v\cdot a$. Two completed records agree by bounded induction on indices with the records as parameters. This gives the power equations and their usual laws by induction on multiplication traces. More generally, in a fixed primitive recursion store each subcomputation as part of a completed trace. Its matrix checks a bounded list of local rules, with the nesting of the definitions fixed. Append one completed step as above. Both truth values of a deterministic total test thus have $\Sigma_1$ descriptions. Finite loops over such tests can carry the whole list of output bits and traces. This justifies bounded searches, products and comparisons with variable inputs. In particular minimizing an integer among passing records below a given bound can use a completed scan with the current least answer, without induction on a formula quantifying over all future solutions.

## 3. The two descents

Compare [F §8.2](../F.tex#L2321-L2391) with [P Lemma 3.1](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.26.0/flt.tex#L297-L440). The following verification uses signed integers coded by signs and magnitudes.

**Factorization.** In the ring of pairs with $\omega^2=-1-\omega$, conjugation sends $\omega$ to $\omega^2$ and gives $N(u+v\omega)=u^2-uv+v^2$. The identity $4N=(2u-v)^2+3v^2$ and its symmetric form give positivity away from zero, and multiplicativity gives cancellation. Norm one gives exactly $\pm1,\pm\omega,\pm\omega^2$ by checking $v=0,\pm1$. For division by $b\ne0$, round the coordinates of $a\bar b/N(b)$ separately. The error norm is at most $1/4+1/4+1/4$, so remainders decrease in norm. The quotient and Bézout coefficient updates are primitive recursive. After at most $N(b)+1$ divisions the last nonzero remainder divides both inputs and is a linear combination. An irreducible not dividing one input therefore gives a unit combination with it, proving primality.

To split a nonzero nonunit of norm $n$ it suffices to search factors with each coordinate of modulus at most $2n$. A split into two nonunits produces nonzero factors. Every factor in the list divides the original element and a list of length $\ell$ has $n\ge2^\ell\ge\ell+1$. Thus $n$ attempted splits, stopping when no split exists, suffice. Match each irreducible against an associate in any second list by primality and cancel, keeping the unprocessed lists. This is bounded by the first length and proves uniqueness up to associates. Orders add, and pairwise coprime factors of a cube are cubes up to units. The same reasoning with absolute value gives integer factorization and extraction of squares and signed cubes. These procedures only require the trace inductions in §2.

**Precision correction.** In the original text the unqualified list bound would fail for the one-term list $[0]$. The preceding nonzero input and multiplicativity exclude it throughout. The revised [F, lines 2337–40](../F.tex#L2337-L2340) now specifies “a list of $l$ nonzero nonunits”. I compared the two versions. This single insertion at line 2339 resolves the wording issue and leaves each use of factorization below unchanged.

**Cubes.** For a signed nonzero triple of cubes summing to zero, the absolute product of the bases bounds every magnitude. Minimize this product by scanning through the bound given by the initial triple. Any prime dividing two bases divides the third and cancels, contradicting minimality. Modulo nine, a cube is zero or one of the two signs, with zero exactly for multiples of three. Three signs cannot sum to zero modulo nine. Exactly one base is divisible by three. Move it to the right, reversing all signs if needed, to get $x^3+y^3=z^3$ with $z>0$ divisible by three.

Write $S=x+y$, $\pi=1+2\omega$, $\alpha=\omega S-\pi y$. Then $S N(\alpha)=S(S^2-3xy)=z^3$ and $\alpha+\bar\alpha=-S$. Hence $S>0$, $3\mid S$, $3\nmid xy$, $v_3(N(\alpha))=1$ and $v_3(S)=3v_3(z)-1\ge2$. Now $\pi^2=-3$ and $N(\pi)=3$. For a signed integer $a$, $\pi\mid a$ implies $3\mid a^2$ and therefore $3\mid a$, with the converse from $\pi^2=-3$. Consequently $\omega S$ has order at least two at $\pi$ and $\pi y$ has order one. Both $\alpha$ and its conjugate have order one. A prime dividing two of $S,\alpha,\bar\alpha$ divides all three, hence $S$ and $\pi y$, and so $\pi$ by the integer Bézout relation for $S,y$. Removing one $\pi$ from each leaves pairwise coprime factors with product $(z/\pi)^3$.

In particular $\alpha/\pi=\epsilon\gamma^3$ for a unit $\epsilon$. Work modulo $3$ in the pair ring. Since $9\mid S$, one has $S/\pi=-(S/3)\pi\equiv0$. Thus $\alpha/\pi\equiv-y\equiv\pm1$. Writing $\gamma=u+v\omega$ gives $\gamma^3\equiv u+v$. This scalar must be nonzero, so $\epsilon$ itself reduces to a sign. The unit list leaves only $\pm1$, absorbable in $\gamma$. Using only reduction modulo $\pi$ here would lose this conclusion.

The $\omega$ coefficient of $\gamma^3$ is $3uv(u-v)$. The trace of $\pi\gamma^3$ is minus three times this coefficient, giving $S=9uv(u-v)$ and $z^3=(3N(\gamma))^3uv(u-v)$. A prime common to $u,v$ divides both coordinates $-y,x-y$ of $\alpha$, impossible. Thus $u,v,u-v$ are nonzero and pairwise coprime. The last equation makes every prime order in each a multiple of three. Write them as $d^3,e^3,f^3$. Then $d^3+(-e)^3+(-f)^3=0$ and $|def|=z/(3N(\gamma))<|xyz|$, contradicting the chosen minimum.

**Fourth powers.** Minimize $c$ in $a^4+b^4=c^2$ among positive triples. Here $a,b\le c$, and a common prime of $a,b$ has square dividing $c$, permitting cancellation. Two odd bases are impossible modulo four, so take $a$ odd and $b$ even. For coprime legs $X$ odd and $Y$ even with $X^2+Y^2=Z^2$, the positive halves of $Z\pm X$ are coprime by their sum and difference and have square product $(Y/2)^2$. Writing them as $R^2,S^2$ gives $X=R^2-S^2$, $Y=2RS$, $Z=R^2+S^2$ with $R>S$ coprime and of opposite parity. At $(a^2,b^2,c)$ the odd square modulo four forces $R$ odd. Hence $(b/2)^2=R(S/2)$ with coprime factors gives $R=h^2,S=2k^2$. The next triple $(a,S,R)$ is primitive because a common prime of the legs would divide $R$. Thus $R=u^2+v^2$, $S=2uv$ with $u,v$ coprime. Now $uv=k^2$ gives $u=j^2,v=l^2$, whence $j^4+l^4=h^2$ and $h\le R<c$. This excludes the stronger square on the right, so also a fourth power.

## 4. The uniform implication and the actual standard bounds

Let $R(k)$ assert the radical disjunction in F with cutoff $k$, and let $\mathcal B(k,d)$ be [the box in F](../F.tex#L2412-L2417). In $\mathcal B$ replace $X^r+Y^r\ne Z^r$ by
$$
\forall u,v,w\ \big(E(X,r,u)\land E(Y,r,v)\land E(Z,r,w)
 \ \longrightarrow\ u+v\ne w\big).
$$
Use $\operatorname{Prime}(r)$ given by $r\ge2$ and absence of $i,j$ with $2\le i,j\le r$ and $ij=r$. For the unrestricted conclusion use the same power graphs, quantifying over $m\ge3$ and positive bases. By §2 these formulas have the intended meaning. One obtains
$$
 I\Sigma_1\vdash
 \forall d,k\ \big(E(2,d,k)\land R(k)\land\mathcal B(k,d)
           \ \longrightarrow\ \mathrm{FLT}\big).
$$

Indeed, in [F, lines 2395–2410](../F.tex#L2395-L2410), if three or four divides $m$, raise all bases to the quotient and use §3. Otherwise the odd part is $m$ or $m/2$ and is greater than one. Its least divisor above one is prime and cannot be two or three. Call it $r$. Raise the initial bases to $m/r$. At this exponent minimize $Z$ in $X^r+Y^r=Z^r$ by scanning triples with each base at most the initial raised right base. Positive inputs give $X,Y<Z$ by strict monotonicity. A common prime of $X,Y$ divides $Z$ and cancellation decreases $Z$. Thus $X^r,Y^r$ are coprime.

A prime divides a positive power precisely when it divides the base, by induction on that power using the prime divisor rule. The product of the distinct prime divisors divides the integer, since after each division the remaining primes still divide the quotient. Apply $R(k)$ to the three powers. Since $Z\ge2$ and $2r\ge10$,
$$
 \operatorname{rad}(X^rY^rZ^r)^3
  =\operatorname{rad}(XYZ)^3\le(XYZ)^3<Z^9<Z^{2r}.
$$
Thus $2^r\le Z^r\le k=2^d$, giving $r\le d$ and $X,Y,Z\le k$, contrary to $\mathcal B(k,d)$. This includes $r=5$. No quintic descent is required. The original possibly imprimitive triple need not be bounded in terms of $k$.

This is [P, Proposition 7.1](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.26.0/flt.tex#L968-L1032) with the indicated trace inductions. For the present terms [A, Theorem 1.1](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/abc4.tex#L204-L227) at $N=3$ gives the same numerical normalization $168\cdot3+590=1094$ and $c^2\le\max\{K(3)^2,\operatorname{rad}(abc)^3\}$. The premise used here is F's first-order theorem. The numerical check against [F, lines 428–431](../F.tex#L428-L431) and [1814–21](../F.tex#L1814-L1821) gives $\log_2R=152$, $\log_2 B=936$, $RB=2^{1088}$. Hence $\log_2(X^3)=60RB+2808<63RB<2^{1094}$ for the scale $X$ of that passage. Integrality gives $X^3+1\le 2^{2^{1094}}$, so $2^{X^3}\le D_{\rm F}/2<\log K_{\rm F}$ using $\log 2>1/2$. There are three exponentiations above $1094$ for $D_{\rm F}$ and one more for $K_{\rm F}$. The older cutoffs in [P §9](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.26.0/flt.tex#L1233-L1291) play no role.

## 5. A direct finite derivation of the graph version

Here is a precise implementation of [the final proof construction](../F.tex#L2418-L2444), refining [P §8](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.26.0/flt.tex#L1115-L1230). Use Robinson arithmetic $Q$ with the three axioms that zero is no successor, successor is injective and each element is zero or a successor, together with
$$
 x+0=x,\quad x+Sy=S(x+y),\quad x\cdot0=0,\quad x\cdot Sy=x\cdot y+x.
$$
These are available in $I\Sigma_1$. Use ordinary natural deduction with equality. All graph and order symbols here expand to formulas in the four-symbol arithmetic language. In particular $u<v$ always abbreviates $Su\le v$. Choose each fresh variable with the least index unused in that derivation.

1. **Arithmetic on numerals.** Produce each numeral sum by the zero equation followed by the indicated number of successor equations, and each numeral product by the multiplication equations followed at each step by this sum procedure. Prove unequal numerals distinct by cancelling common successors. For $i\le j$ witness $\bar i\le\bar j$ by $\overline{j-i}$. For each ordinary $j$ derive
   $$
   u\le\bar j\ \longrightarrow\ \bigvee_{i=0}^j u=\bar i .
   $$
   Given $u+w=\bar j$, if $w=0$ the last branch holds. If $w=Sv$, then $j=0$ gives a contradiction, and otherwise successor injectivity gives $u+v=\overline{j-1}$. Insert the preceding derivation in that branch. This is an external recursion on $j$ producing a derivation without an induction axiom. It also proves negative numeral comparisons by eliminating all the branches.

2. **Read any alleged power record.** For fixed ordinary $a,n$ produce
   $$
   Q\vdash\forall t\ (E(\bar a,\bar n,t)\ \longrightarrow\ t=\overline{a^n}).
   $$
   Open the two existential witnesses as fresh variables. Begin with $B(C,d,0,1)$. At stage $i<n$ use the preceding $B(C,d,\bar i,\overline{a^i})$, which includes $\overline{a^i}\le C$. Insert the numeral proof of $\bar i<\bar n$ and instantiate the recursion clause. Replace the product by its numeral using step 1. After exactly $n$ such steps the final uniqueness clause gives the desired equality, also when $n=0$. Discharge the witnesses and generalize. There is no need for $Q$ to prove the existence of a single long record, or division for variable moduli.

3. **Leaves.** For ordinary $b,d$ iterate over $r=0,\ldots,d$ and $X,Y,Z=0,\ldots,b$. If $r<5$ or any base vanishes, step 1 refutes the corresponding hypothesis. For $r\ge5$ scan $(i,j)$ lexicographically over $2,\ldots,r$ in both slots. Insert the first pair with $ij=r$ as numeral witnesses contradicting the prime test if one exists. For a prime $r\ge5$ and three positive bases, obtain the three conditional equalities of step 2. Evaluate the sum of the first two numerals. If it equals the third, return this tuple as failure. Otherwise use the numeral inequality and equality substitution and discharge the assumptions. This branch does not need an internal proof of primality.

4. **Assembly.** Given derivations of $\phi(\bar i)$ at every $i\le j$, take fresh $u$ with $u\le\bar j$. In each branch of step 1 use equality substitution on the argument places of $\phi$ to conclude $\phi(u)$. Disjunction elimination, discharge and generalization give $\forall u\le\bar j\,\phi(u)$. Apply this rule in the order $Z,Y,X,r$ to the leaf implications. All subderivations have fresh eigenvariables. Thus if the generator succeeds it gives $Q\vdash\mathcal B(\bar b,\bar d)$.

For the actual closed pair let $e_0=1094$ and $e_{i+1}=2^{e_i}$ externally for $i=0,1,2,3$. Apply step 2 four times, each time substituting the previous equality into the next exponent. With $t_0=\overline{1094}$ this yields, after step 4 at $b=e_4,d=e_3$,
$$
 Q\vdash\forall t_1,t_2,t_3,t_4\
 \left(\bigwedge_{i=0}^3 E(2,t_i,t_{i+1})
           \ \longrightarrow\ \mathcal B(t_4,t_3)\right).
$$
The conjunction is just four displayed graph instances, with all cutoffs accounted for. Exposing the records in antecedents puts the sentence in universal form with bounded checks. Every loop in the generator is fixed by its input numerals and repeated multiplication. This describes a finite derivation by explicit rules, with a failure exit whose impossibility is justified next.

## 6. External success and conclusion

The published input is Andrew Wiles, [*Modular elliptic curves and Fermat's Last Theorem*](https://annals.math.princeton.edu/1995/141-3/p01), *Annals of Mathematics* (2) **141** (1995), no. 3, 443–551, [DOI 10.2307/2118559](https://doi.org/10.2307/2118559). I checked the JSTOR edition at the [odd-prime convention before Theorem 0.2, p. 447](https://sites.math.rutgers.edu/~zeilberg/EM22/AW1995.pdf#page=6) and [Theorem 0.5, p. 448](https://sites.math.rutgers.edu/~zeilberg/EM22/AW1995.pdf#page=7). The theorem applies to rational $u,v,w$ and an odd prime $p\ge3$, and forces $uvw=0$ if their $p$th powers sum to zero. The [other typesetting](https://wstein.org/edu/Spring2003/21n/papers/Wiles%2CModular_Elliptic_Curves_and_Fermats_Last_Theorem.pdf#page=6) adds a parenthesis giving an all-exponent version. The application uses only odd primes at least five, also insensitive to the extraction discrepancy at three recorded in [FL-W01](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/flt/checks/wiles.md).

I checked the journal entries and searched for subsequent errata and corrigenda by title, author and DOI. The [history on pp. 453–454](https://sites.math.rutgers.edu/~zeilberg/EM22/AW1995.pdf#page=12) distinguishes the incomplete 1993 argument and the replacement using [the Taylor–Wiles companion](https://annals.math.princeton.edu/1995/141-3/p02) in the same issue. The correction notices on [pp. 484 and 486](https://sites.math.rutgers.edu/~zeilberg/EM22/AW1995.pdf#page=43) concern Theorem 5.3 of [Wi3, a 1980 paper](https://sites.math.rutgers.edu/~zeilberg/EM22/AW1995.pdf#page=110). No subsequent correction affecting Theorem 0.5 was found. The Crossref API was unavailable for this pass. [FL-W02](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/research/flt/checks/wiles.md) reports a separate metadata check. No independent theorem about Hecke algebras is applied.

At a failure exit the three ordinary nonzero rationals $(u,v,w)=(X,Y,-Z)$ with $p=r$ would satisfy that zero sum, since $r$ is odd. This contradicts Theorem 0.5 without any further hypotheses on the bases. Thus the fixed derivation exists. In $I\Sigma_1$ the four records exist by §2, and Theorem 1.2 supplies $R(t_4)$ for their unique output. Apply §4. This proof uses no reflection principle and no inference from all numeral instances to an arithmetic universal generalization. An existential cutoff alone would not justify §5. No enumeration or machine expansion of the tree is claimed or needed.

I found no remaining mathematical or source gap in this reduction. This verdict is confined to the implication from Theorem 1.2 and the external theorem application.
