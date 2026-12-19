# Four corrections at the quasithin and pushing-up applications

The numbering follows [Selected Departures](https://cfsg.axiommath.ai/CFSG_errata.pdf).
Source references are to [CFSG at `a41915e0ff87cecea74bdae2913db9b498a39c90`](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90/CFSG).
Under `Quasithin`, write `B`, `E`, `H` and `V` for `Background`,
`EmptyFaithful`, `H13` and `Vol2`. Line numbers refer to the Lean sources.
This is a mathematical check of the applications. No Lean replay is asserted.

## Case 5

Aschbacher–Smith I C.1.34(4) cannot give $C_Q(L)\le Z(G_0)$, as the
$F_4(2)$ example shows. `B/C134L32CorrM` 16–36 keeps the splitting
$Z(Q)=C_Q(L)\times[Z(Q),L]$, the nontrivial fixed factor and the marked
natural and dual layers. See [the corrected minimal-parabolic input](../T19/MS.md),
§4. At II 15.3.23, `E/TopAssemblyFrontier21` 1741–1747 uses distinct
inputs for the initial alternatives and the closing argument.

In the sixteen case put $V=V_M$, $R=C_T(V)$ and $S=T\cap N_G(V_1)$.
When $Y'=Y$, $[V,Y_L]\ne1$ and $S$ normalizes $L$, the exchange by
$t'\in T\setminus S$ and uniqueness over $\langle Y,T\rangle$ give the
square bound. `E/SzC4SqCond23` 64–90 checks the pair $(LS,S)$, its
component and the map onto $\mathrm{SL}_3(2)$ with kernel $O_2(L)$.
Applying the theorem only at $(LR,R)$ would lose this argument.

The extra assertion $[V,Y_C]\nleq C_Q(L)$ in `E/SzC4Close` 108–125
comes from `E/Stellmacher/L3YC/Final` 24–74. The ambient centralizer
analysis locates a surviving label $c_1$ in $C_Q(L)$ centralized by $S$,
identifies it with the marked $c_0$, and excludes the remaining rows at
that same centralizer. Use `l3YCCommNotCentral_of` at the given simple
table with 14.1.11, 14.1.13 and the five indicated A.3 inputs
([shared inputs](../T19/Shared.md), [sixteen case](../T19/Sixteen.md)).
This keeps the actual involutions and proper centralizer throughout.
The resulting nontrivial 2-group normalized by $L,T,Y$ has normalizer
in $M$ by uniqueness, contradicting $L\nleq M\cap I$
(`E/S153G23` 40–51).

## Case 6

A nonsplit cover of $L_2(4)$ may have $n(H)=1$. `E/E22NW` 18–50
separates the structural E.2.2 answer from numerical clauses.
`E/A38c12FieldOne` 25–46 and `E/SzPS8Field` 16–31 use the marked
field and Borel data in [the local reduction](../T19/Local.md), §2.

`V/Ch6Assembly` 12–44 tests for an $H^*$ with $n(H)>1$. In its
absence, after the $A_5$ module alternative, a listed Lie quotient still
invokes 5.2.3S. The residual hypotheses in `V/Ch6Defs` 12–17 separately
require $n(H)=1$ for every relevant $H$ and exclude those quotients.
For 6.1.5, 6.1.19 and 6.1.25 see `H/QTH13SlotRed0305SlicesPlus`
845–888, 919–920, `V/Ch6Sec1Lem5` 57–65, `H/F112DSL2Ch6Slices`
690–702 and `V/Ch6Sec1Lem25` 14–27. On this domain 6.1.5 splits
on whether the Borel normalizes the designated subgroup. Odd distance
in 6.1.19 forces field exponent two and an $S_3$ parabolic rules out the
abelian alternative. In 6.1.25 the marked quotient at the chosen $l$
gives the field exponent before the universal conclusion over components. The separate
exclusion of large characteristic-two sections in F.7.13(2)
(`V/Ch6InputsF7` 13–30) is supplied in `V/Ch6Sec2Lem8`
153–158, 188–190, 420–422, 543–544. The actual proof in
`V/GoldschmidtF713Two` 19–53 even obtains the index-two conclusion
from the E.1 configuration without using that extra exclusion.

For 13.2.8, under failure of centralization, `H/A5S1328VertexA5`
22–80 and `H/A5S1328Blk2` 140–145 give
$\Omega_1 Z(T)\cap C_G(K)=1$ and $O_2(KT)=V_H$. On the even-weight
five-letter module the fourgroup acts regularly on the four remaining
letters. Projection to those letters identifies the restriction with a free
module. `H/A5S1328Blk3` 17–45, 180–197 adjusts two lifts to commuting
involutions above the four. Hence `H/A5S1327a` 66–79 obtains
$1<n(H)$ before applying 5.2.3. The lift search is bounded by pairs
in $T\cap K$, independently of any equality of parameters.

## Case 7

For Solomon–Wong 2.16 use `P=CGT/PushingUpLit` and `D=P/T2KSW`.
In `P/Statements` 32–40 the simple group has characteristic two type
and the given subnormal block is in a unique maximal 2-local.
`D/Defs` 12–35 tests the actual triple commutators of $T$.
Put $E=C_T(L)\ne1$, $V=\mathrm{blockU}(L)$, $W=O_2(L)$,
$D_0=C_T(V)$. See `D/Print55` 18–26 and `D/FieldAutNonsplit`
383–393 for the reduction to $T=(T\cap L)D_0$.

If $W\nleq VE$, `D/NonsplitWC` 160–254, 291–485 forces $n=2$,
places all involutions of $T$ in $D_0$ and finds an elementary abelian
$B\le D_0$ meeting each $gEg^{-1}\le T$ nontrivially, with
$kBk^{-1}\le D_0$ implying $k\in M$. For $1\ne y\in B\cap gEg^{-1}$,
$g^{-1}Bg\le C_G(g^{-1}yg)\le M$. Conjugation inside $M$ takes this
group into $T$, hence into $D_0$. Rigidity gives $g\in M$, proving
weak closure of $E$ (487–517). The Timmesfeld pair identification and
$2^{3n}|E|<|T|$ exclude this case (519–597). These subgroup and
conjugator tests use finite tables and the [marked list](../T22/Pushing.md),
§§4–5. They require neither an invariant complement in $W$ nor a
quaternion-product quotient.

## Case 54

In II 10.2.5 put $X=O^2(P)$, $T_1=N_T(L)$,
$K=\langle X^{\langle N_G(T_1),P\rangle}\rangle=K_1\vee K_1^s$.
Here $P$ is maximal in $L_0T$ over $T$ and $K_1/O_2(K_1)\cong L_2(p)$.
`V/Ch10SecQ5G1` 12–46 separates the conjunction
$p\equiv\pm3\bmod8$ and $O_2(X)\le O_2(K)$. On the complementary
branch only the implication from this congruence to noncontainment is
used. In particular nothing implies noncontainment at $p=47$.

For the elementary nine, `V/Ch10SecE9D` 15–24 explicitly disposes of
the $A_4$ alternative when the projected group has trivial 2-core,
since its core would have order four. `V/Ch10SecE9R` 15–19,
`V/Ch10SecE9T` 15–40, 170–177 and `V/Ch10SecE9ZE` 109–143 exclude
two distinct marked parabolics both retaining the exceptional data,
sharpened to $p\equiv 11,13\bmod24$ for each. One
satisfies `PtCond` (`V/Ch10SecE9W` 36–39), so $X$ fixes the
$T_1$-fixed points of $U_L$ modulo $C_G(L_0)$. Using 3.2.2(8),
B.5.6 and B.4.8(3), `V/Ch10SecE9ZM` 42–146 and
`V/Ch10SecE9ZQ` 17–31, 83–131 extend the calculation on the two
interchanged sections of order eight. For odd-order $x\in P$ and
$w\in\Omega_1 Z(T_1)$ the resulting $xwx^{-1}w^{-1}$ belongs to an
elementary abelian 2-group and centralizes $L_0$. Since $x\in L_0$,
iteration kills this commutator by an odd power. Thus $X$ centralizes
$\Omega_1 Z(T_1)$, and the same holds for its indicated normal closure
$K$. Now `V/Ch10SecE9ZE` 45–107 finds $1\ne v\in U_L\cap\Omega_1 Z(T_1)$
with the required Sylow centralizer. The two components in $K$ and
$L^t$ in $C_G(v)$ contradict the marked component list. The pair
input here is obtained directly from A.3.12 at `V/Ch10Reselect/Wire10A`
585. All flags and fixed spaces are bounded by the displayed finite modules.
`V/Ch10Reselect/Wire10A` 593–604, 632–635 and `V/Ch10SecB5Main`
40–75 return $N_G(T_1)\le N_G(L_0)$ at [the Chapter 10 application](../T20.md),
§3.
