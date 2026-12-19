# Standard subgroups and small alternating sections

The revision is [AxiomMath/CFSG a41915e0ff87cecea74bdae2913db9b498a39c90](https://github.com/AxiomMath/CFSG/tree/a41915e0ff87cecea74bdae2913db9b498a39c90).
Source names below are relative to CFSG/LocalAnalysis/OddStandard unless
otherwise specified. The numbers follow [Selected departures](https://cfsg.axiommath.ai/CFSG_errata.pdf).
The certificate references identify the finite statements used by the
proofs. No independent certificate replay is claimed.

## Case 33

**The standard $L_3(4)$ subgroup**

In Makhnev's Lemma 5 the field action can enlarge the centralizer.
In the $S_5$ action on the Levi quotient every 3-cycle leaves a pair
whose transposition commutes with it. Changing that cycle does not
remove the problem. Neither the divisor-six estimate nor the preliminary
reduction depending on later conclusions is needed.

At **RouteWStdONan 214–219, 376–378** the odd-center cyclic case uses
Seitz. For even center, **L34EvenSylowBal 23–37** retains standardness
of the specified $L$, trivial odd cores at all involution centralizers
and cyclic Sylow 2-subgroups in $C_G(L)$. **ChengHeldMain 35–57** and
**ChengHeldFinal 12–17** separate central 2-parts two and four, exclude
the first, and treat the field action explicitly in the second. The
surviving unitary configuration gives an isomorphism between a Sylow
2-subgroup of $G$ and one of O'Nan. **ONanEndConsumer 24–29** passes
this isomorphism and balance to the recognition of **ONanEndStage 173**
and **RouteWStdONanB2 12–15**.

[14 §2.1](../T14.md) applies [15 §2](../T15.md) to the original marked
standard subgroup. The fixed simple quotient bounds $|G|$, so the
corrected ordinary implication on those bounded tables suffices.
At the new component of [14 §6.2](../T14.md) first obtain standardness
and split the centralizer anew. For the hereditary application in
[16 §5](../T16.md) the bound belongs to the outer problem only.

## Case 43

**The special group in Fritz II**

The two fixed subgroups in Lemma 2.6(a) leave several possibilities
of order 256. The application at 3.19 has more data. The Fz files are in
SmallF3/FritzII. In **FzL319 15–26**, **FzL319Core 17–38** the
marked $T_2$ is Sylow in $N_G(W)$ and is assumed non-Sylow in $G$.
Thus $W$ cannot be characteristic in $T_2$. Otherwise
$N_G(T_2)\le N_G(W)$, contradicting the normalizer condition in a
larger 2-group (**FzL316A 189–202**).

After identifying $P$ with $\operatorname{UT}_3(4)$, normalize the
fixed-point-free action of order three. Test the three commuting
operators on $P$ and the marked generator of the first fixed subgroup.
For example the inversion used in **FzL319Triple 160–167** follows
from the actual action on $W$ and the inclusion $E\le W$. In
**FzL319Spec 22–62, 75–99** and **FzL319SpecA 9–15** the test on
$P\rtimes C_2^3$ either provides the marked generators or makes $W$
invariant under every automorphism. The latter has just been excluded.
The former gives three commuting quaternion pairs with the prescribed
square relation and an involution exchanging the first two pairs,
generating the full group of order 512 (**FzShape 16–29**).
This distinguishes the special subgroup from its extension.

The finite input **Certificates/Certificate441782 12–15** uses
**Certificates/Kernel/FzUT/Norm 411**, **ClassA 12** and **AutW 166**.
All actions and automorphisms can be tested on the tables of sizes
64 and 512, with generation by finite closure. **FzU33Holds 30–40**
passes this result through **FzY5 75** to the nonabelian branch of
**FzMain 37–45**. The resulting $U_3(3)$ application is within the
fixed small-field implication of [14 §2.1](../T14.md).

## Case 68

**Lifting the three-dimensional action**

Here and in Case 69 prefix the source names by AltStdSmall4.
Solomon II, Lemma 4.6 concerns the two options in **Defs 91–100**.
Suppose $T\simeq C_4^3$. **G2Start 216–219**, **G2Defs 32–86, 99–114**
start with $A=T$ at $k=2$ and maximize $|A|$ among
$A\simeq C_{2^k}^3$ with the specified $E=\Omega_1(A)$, scalar
action of $z$ and full $\mathrm{GL}_3(2)$ action on $E$ from the
specified normalizer. This is a bounded search since $2^{3k}\le |G|$.

If some 2-subgroup of $C_G(E)$ has order greater than $2|A|$, the
step constructs $A'=C_P(A)$ of order $8|A|$ in the relevant local
2-group $P$. **G2Frat 171–195** adjusts each representative by an
element centralizing $E$ so it normalizes $A'$ with the same induced
matrix. **G2Next 337–343** gives the next level, contradicting
maximality. At the terminal level **G2TermHolds 9–23** uses the
characteristic-subgroup and exponent tests for $k\ge3$, with the
remaining exponent-eight case and $k=2$ checked in the concrete
models of **G2Psi 376, 462**. Thus $T\simeq C_2^6$. The argument
establishes the Sylow positions where needed and avoids the unsupported
fusion restriction in the printed transfer step.

## Case 69

**Overgroups on the six-space**

For Solomon II, Lemma 4.7, **HbarCases 96–139** transports the action
of $N_G(T)$ to a subgroup $X$ of $\mathrm{GL}_6(2)$ containing
$B_0=\operatorname{diag}(\mathrm{GL}_3(2))\langle z_0\rangle$
with $C_X(z_0)=B_0$. In **GL62Defs 87–95, 144–162, 189–205**,
$z_0(v,w)=(v+w,w)$. Adjoining the swap generates $\mathrm{GL}_2(2)$
on the pair of coordinates. It centralizes the diagonal factor and
meets it trivially, giving the missing $L_3(2)\times S_3$ of order
1008. **Certificates/Certificate36405 10–11** and
**Certificates/Kernel/GL62/Facts 530–549, 576–648** give the five
possibilities, of orders $336,1008,56448,120960,362880$. This is a
fixed matrix problem with both inclusion and centralizer tests retained.

Independently **G1 298–339, 340–392, 396–408** assumes
$2^{11}\nmid |N_G(T)|$, forcing $TS_0$ of order $2^{10}$ to be
Sylow there. Odd ambient index gives an extremal conjugate in the
marked index-two subgroup. Even index gives an element normalizing
$TS_0$ outside $N_G(T)$. The centralizer tests rule out both cases.
Since $C_G(T)=T O(N_G(T))$, **HbarOrder 80–116** gives $32\mid |X|$,
excluding 336 and 1008. The larger orders still require separate
arguments in **ChainW 24–38**.

Both corrections enter **ChainHolds 31–55** and **CTOdd 44–66** at
the inner cases through degree eleven and the outer cases through
degree nine. See also **AltStdCycTwoOddTwoHolds 15–26** without the
prefix. [13 §§4–6](../T13.md) handles those degrees independently by
[small interchanges](../../../HighRank/standard/SmallInterchanges.md)
and the [degree-eleven calculation](../../../HighRank/standard/Eleven.md).
Only the outer cases at ten and eleven remain there. Thus the two
small-case inputs drop out at that specialization. In particular
**CFSG/Yardstones/M0362f3a873a3/AltCyclic 39–48** uses its small-nine
input only below ten. The four-point application inside unbalanced
recognition uses [FourPoint §6](../T13/FourPoint.md) at eleven.
