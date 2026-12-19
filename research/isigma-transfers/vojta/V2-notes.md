# Uniform extraction of a Vojta cut with one existential induction scheme

These working notes develop the search proposed in [the feasibility study](FEASIBILITY.md). They concern the variable-input assertion of the [PA manuscript](../../../releases/vojta-v1.0.0/vojta.tex), §§1 and 8. The proofs are in [V2.tex](V2.tex) and [V2-search.tex](V2-search.tex). The [record of applications and checks](V2-record.md) distinguishes the model argument from its arithmetic and geometric inputs.

## What must be extracted

The input is a number $u$. It determines an integer $C$ in positive dimension, a chosen affine chart or the rules for finding one, the point and contact tests and all the data for the heights. A separate lower witness $a$ for the presentation need not be computable from $u$. We want a run $t$ and a cut $z$ independent of $a$. The useful logical form of the promise is

$$
 V(u)\ \equiv\ \exists a\,\forall q\,R(u,a,q)
$$

with a primitive recursive matrix. The two assertions that matter have schematic forms

$$
 \forall u,a\ \bigl[(\forall q\,R)\to
       \exists t,z,s\ (\operatorname{Run}(u,t,z)\land E(u,z,s))\bigr],
$$

$$
 \forall u,a,t,z,w\ \bigl[(\forall q\,R)\land
      \operatorname{Run}(u,t,z)\land P(u,w)\land O(u,z,w)
           \to\exists W\,J(u,w,W)\bigr].
$$

Here $s$ is an algebraic point proving the open nonempty. $J$ is a **sufficient** primitive recursive contact test. Moving a counterexample to $R$ into each existential block gives two $\Pi^0_2$ assertions. The predecessor of a proof of either one need not provide any algorithm to find $a$. A primitive recursive bound obtained for the first assertion could depend on $a$, but the executed search is constructed independently and deterministic. This is why the auxiliary witnesses can be removed from the program input.

To handle the universal precision quantifier take

$$
 \Delta_C=h_{K_X+D}-d(F)-N_W-\epsilon h_A-C .
$$

Compute $q_2$ with absolute error at most $1/4$. Demand $q_2\le-1/4$. In the generic argument use $C-1$ to get $\Delta_C\le -1$, whence $q_2\le-3/4$. No comparison at an unknown equality threshold occurs in the search. For dimension zero choose the integer above an outward bound plus one, making the same test succeed with $W$ empty.

## Why the upper sort has a universal language

For a finite list of axioms with arbitrary alternating prefixes, the Skolem choices verifying a successful ground test can require unbounded minimization at every step in a term. Even when each term has a number code, primitive recursion on this evaluation does not follow. Full arithmetic induction in the smaller model can also exceed the desired induction in a more basic way. For a fixed computation predicate $D(u,j)$ let $T(u,w,j)$ be $\neg D(u,j)$ and let all other tests be true. A proof of $\forall u\exists j\,D(u,j)$ in the smaller model alone excludes the pair. Any upper bound on the first obstruction proves $\forall u\exists j\,D(u,j)$ again. A search theorem insensitive to the induction assumed below would therefore transfer arbitrary totality assertions.

Instead require only universal consequences of $I\Sigma_1$ in the language of primitive recursive definitions. One can enumerate such consequences together with their proofs. The contradiction resulting from a pair exclusion mentions an **externally fixed finite vocabulary**. Its upper functions all have primitive recursive interpretations. A ground term, however long, can be evaluated by a single primitive recursion on its parsed nodes, with a fixed finite case distinction. There is no uniform interpreter for all primitive recursive definitions in this argument. Function symbols used merely for tables or diagram identities in the contradiction must be retained just like symbols used in the universal axioms.

For the inverse direction, build a tree of binary prefixes of the atomic diagram. Test all clauses at stage $l$ whose atom codes are below $l$. Generate stages by bounds on the *arguments* of a clause constructor. Include all output atoms even when their codes exceed the bound. For a term $t$ and an old number $m$ the end-extension clause

$$
 t<c_m\ \Longrightarrow\ \bigvee_{i<m} t=c_i
$$

is evaluated by bounded search in the lower model. A positive disjunction has a lower witness even for nonstandard $m$. If a stage is satisfiable it gives a prefix of its length. Every clause survives into every later stage. A path therefore meets even the clauses containing long strings. Representatives are arbitrary lower numbers parsed as terms, with invalid codes replaced by the zero term. Only ordinary formulas of fixed complexity are interpreted over this quotient.

## Two different uses of tables

For a lower finite family of existential questions using the upper presentation, one may maximize the number with simultaneous witnesses. For example a nonzero rational polynomial vanishing on a subtuple of an upper rational point has a lower index for its coefficients, and the upper value can be read using the presentation. The maximum gives a simultaneous negative answer for every unrecorded case. A finite family of $\Pi_1$ questions works by complement.

For a lower finite family of *total* choices $\exists y\forall z\,R(i,y,z)$ the collection scheme bounds $y$ uniformly. Test all lower finite pairs $(i,y)$ for a counterexample and choose surviving witnesses. A family of arbitrary existential-universal questions with unknown truth values is different. In particular
$$
 \exists D\in M\quad\forall m>0\text{ in }M\quad mb_D<H
$$
does not reduce to the first argument when $D$ is unbounded. One must arrange degree choices in the determinant argument using positive finite evidence or supply a bound in advance. An induction on correct answers to all such choices would be unsafe.

Suppose instead a lower table has already given names $e_0,\ldots,e_{l-1}$ of upper values. To use that list as **one upper object**, induct on existence of an upper name for a code of the desired prefix. The test for a prefix is bounded lower quantification over the presentation. The successor uses primitive recursive upper append and the surjection of names. Conversely, for an upper list of old length, each entry has a name and the same lower induction supplies a list of names. If every entry is old one can find every old value at once. This is the part of the proof that justifies using a whole table across the two sorts.

## Cut proof for uniform primitive recursive witnesses

The model arguments of [the ERH paper](https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex), Appendices A and B, are convenient here. For the passage to the upper sort one can go directly after a bound in $I\Sigma_1$.

Suppose no fixed primitive recursive $F$ has a proof that $F(a)$ bounds a witness to $R(a,y)$ despite a proof of totality. Each candidate then admits a failure in some model. Seek an element $d$ below every witness and an increasing sequence $b_0,b_1,\ldots<d$ beginning at $a$ with the following two properties.

* $b_{j+1}$ dominates every standard primitive recursive function evaluated at $b_j$.
* Every existential query among the first $j+1$ fixed templates on parameters up to $b_j$ has the same bounded answer at $b_{j+1}$ as at $d$.

In a finite fragment fix the length $h$ and dominate the required functions by $G(x)>x$. Count all the existential questions for the first $h$ templates on parameters up to $x$ by $r(x)$. Each bounded truth bit can rise just once. Set $C_h(x)=x+1$. Given $C_{j+1}$ take $u_0=G(x)$, $u_{i+1}=C_{j+1}(u_i)+1$ and $C_j(x)=u_{r(x)+1}$. The disjoint intervals $[u_i,C_{j+1}(u_i)]$ for $i\le r(x)$ cannot all have a rise. Use a constant interval and continue inside it. Since $h$ is fixed, $C_0$ is primitive recursive. Take a model with failure through $C_0(a)$ and run these choices there. This proves finite satisfiability.

The cut up to the $b_j$ in a model of all requirements is closed under the primitive recursive functions. An existential formula in the cut with bounded matrix can be read with search bound $d$ in the ambient model. This gives induction on the cut by looking for a least failure below a specified counterexample. It contradicts the provable existence of a witness in the cut. Bounded search using the resulting $F$ gives the desired primitive recursive function with its universal correctness assertion. No fixed complexity estimate for $F$ is promised.

## Collection and paths

A tempting shortcut is to take an arbitrary path coded in an elementary extension and restrict it to a cut. The restricted set may have no bound on positive witnesses for a lower finite list. Instead choose the path to control all the halting tests for its oracle. At each length $b$ ask for the lexicographically largest set $D_b$ of the first $b$ queries that can be forbidden while retaining a tree of unbounded height. There is one lower code for all these answers by the lower induction applied to emptiness-of-level searches for all $2^b$ choices. The $D_b$ are coherent, since any smaller successful choice can be extended by forbidding no more queries.

The simple queries that halt exactly at positive bits determine a path. To verify a prefix, work above a bound for all its bit queries. For a forbidden bit, a bounded positive trace would remove every sufficiently long contrary string. For an unforbidden bit, adding it would leave an empty level. Collection for the searches for these empty levels gives a common level on which all the desired bits are forced. The same reasoning for any query shows that the jump of the path joined to the old oracle is bounded-definable in the old jump. One thus preserves induction and collection for parameters including the path. This construction is used externally to supply the lower model. The actual program performs only finite truth table tests.

## A finite logarithm calculation

The initial precision argument used the geometric remainder for the series of $2\operatorname{arctanh}((t-1)/(t+1))$. To justify multiplication of a variable number of positive algebraic arguments inside the universal upper theory, the following check avoids an induction on an assertion at all precisions.

For $1\le x\le y\le4$, let $u=(x-1)/(x+1)$, $v=(y-1)/(y+1)$, and let $P_s(t)$ be the sum through index $s-1$ in that series for $\log t$. The difference of each odd power divided by its exponent lies between the corresponding preceding powers times $v-u$. Hence

$$
 2(v-u)\frac{1-u^{2s}}{1-u^2}
 \le P_s(y)-P_s(x)\le\frac{2(v-u)}{1-v^2}.
$$

The lower expression is $(y-x)(x+1)(1-u^{2s})/(x(y+1))$, at least $(y-x)(1-(3/5)^{2s})/y$. The upper expression is $(y-x)(y+1)/(y(x+1))$, at most $(y-x)/x$. These final two bounds apply unchanged to the interval with endpoints multiplied by $b$ whenever the endpoints stay in $[1,4]$. For $a,b\in[1,2]$, split $[1,a]$ into $l$ equal subintervals. The increments of $P_s(bt)$ and $P_s(t)$ differ there by at most $1/l^2+(3/5)^{2s}/l$. This yields the product law to any required error. The second use with $2$ and $ab/2$ handles the carry in the integer binary exponent. All tests at a fixed subdivision and truncation are exact ordered algebraic computations.
