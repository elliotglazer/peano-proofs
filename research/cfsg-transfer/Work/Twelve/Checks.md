# Proof checks and local models

## Input and scope

This reading uses the following T19 sources at the indicated
SHA-256 digests.

~~~text
b358c66b8b082c468c9717dda150d01b151520d5d8fd5d0fd22aa4342689bff2  ../T19/PROJECT.md
826adbbbaa765b79f4a649ffc4ee7a93103d7f8a9a1b77023015dac203ca4b9d  ../T19/01-four.md
476e77712ed3b436eb85a1da5416f0790c96d7a9c5b1c2c1317b4846f97c52ee  ../T19/13-neighbor.md
~~~

The [T19 local comparison](../T19/13-neighbor.md#L102-L111)
also records the match at (66). The independent contradiction
in [Exclusion](Exclusion.md) has the four hypotheses listed
there. Its use of T19 is only to verify that those hypotheses
hold in the proposed application.

## Checks of the two counts

1. The centers of the two involution centralizers are not
   assumed isomorphic. With $I=C_G(\delta)$ the first use
   of $P=C_Q(\delta)$ is the equality $C_C(\delta)=P$.
   The size of the $\delta$ orbit in $C$ can be computed
   before any decision on fusion in $G$. Its three cosets
   modulo $A$ each contribute four involutions, all conjugate.
   The characteristic subgroup $P'=\langle z\rangle$
   then forces $N_I(P)=P$ and excludes additional Sylow
   order in $I$.
2. The inclusion $P\le M$ used to trap $O_2(I)$ follows
   from $P\le Q\le T=C\cap M$. The image of $C_M(\delta)$
   on $V$ is all of $S_3$ since (1) already consumes the
   entire orbit under $N$. The equality $O_2(I)=F$ uses
   characteristic two in $I$ exactly once. In particular
   one cannot use this argument at $C_2\times S_5$.
3. The $96$ in (6) counts ordered pairs, including both
   orders of a pair of distinct entries. No pair is used
   twice since the first entry outside $Q$ specifies its
   Sylow group in $C$ and the square of the product specifies
   the central involution. A lower bound suffices, so there
   is no need to analyze any other central pairs.
4. In the mixed count only the first coordinate belongs to
   $\mathcal Z$. No factor of two is allowed. Products of
   order greater than four are harmless at $z$ because
   the upper bound counts all possible pairs even without
   the power condition. At $\delta$ normality of $V$ in
   the second centralizer implies the product squares
   into $V$, excluding every order greater than two for
   an assignment to $\delta$. Thus the proof uses the upper
   bound $360$ at $z$ and the exact value $3$ at $\delta$.
   A calculation of the exact value at $z$ in one local
   model is supplementary.

## The other Sylow order

I checked [T19 §§3–5](../T19/13-neighbor.md#L56-L100)
separately. At $|T|=128$ there is an extra involution $t$
outside $J$ with $[t,w_i]=z_{i+1}$. It is distinct from
$\delta$, which is the extra class representative used
in Exclusion at order $64$. In T19 notation $[t,\delta]=1$
by taking the three commutators in $V$ and $[t,J]=V$.
Thus $C_N(t)=\langle V,t,\delta\rangle$ has order $16$.
Conjugation by a transposition reverses the three indices
and hence changes the commutator values to $z_{i-1}$,
those of $t\delta$. Injectivity modulo $V$ in T19 §2
gives $tV\mapsto t\delta V$. The indicated subgroup
is therefore normal in $M$ with normalizer $M$ by maximality.
$C_M(t)$ projects to an odd group in $M/N$, with kernel
$C_N(t)$. The normalizer condition in any 2-group containing
$C_N(t)$ and centralizing $t$ now shows $|C_G(t)|_2=16$.

In $P/A$, the moving plane for a Sylow three maps
isomorphically to $P/K$, so the extra generator cannot
be added to $Q_0$ without changing the square test modulo
$Z$. In detail, $r^2=k_*^2=z$ whereas $(rk_*)^2=z_2$
using (63), and multiplying by $A$ preserves these squares
modulo $Z$. Every member of $Q_0$ has square in $Z$.
This puts $r$ in $Q_0$ and
$J\cap Q_0=A\langle r\rangle$ of order $16$.
Consequently $T_0=JQ_0$ has order $64$ and intersects
$N$ in $J$, as $Q_0$ moves $V$.
The involutions in $T_0$ lie in $J$ or $Q_0$ by the same
triangular action on $A$ as in Exclusion §2. They are
conjugate to $z$ or $\delta$ by the cosets in $J/V$ and
$Q_0/A$. Both representatives have centralizer of 2-part
at least $32$ since the $T$-orbit of $\delta$ is contained
in $\delta V$. Thus $t$ is outside $T_0$ with no conjugate
inside. The transfer on the odd number of cosets of $T$
to $T/T_0$ has value $tT_0$ at $t$. Every two-cycle
contributes one, and each fixed coset contributes
the nontrivial element. This contradicts perfectness.
Here simplicity of the original table supplies perfectness
for this separate exit.

## Replay

Run `python -B -X utf8 check.py` with Python 3.10 or later
from the directory of [the script](check.py). There are
no input files, random choices or third-party libraries.
The saved stdout is [checks.txt](checks.txt). The script
returns zero on success and raises an exception on
unexpected results. It prints the counts and the rejected
changes in deterministic order.

The first test table is
$(Q_8\circ Q_8)\rtimes S_3$. A quaternion has a sign
bit and an unsigned label $1,i,j,k$. Quotient the pair
by simultaneous negation. Permute $i,j,k$ in both factors
and change the signs of all three on odd permutations.
Use $z=(-1,1)$, $v=(i,i)$, $w_0=(j,j)$, the transposition
of $j,k$ for $w_1$, and $w_2=w_1(i,1)$. The program
checks the group laws, commutator and square formulas,
orbits in this centralizer, and the required pair counts
using explicit multiplication. A second table tests the
mixed pairs inside $C_2\times(V\rtimes S_3)$ with the first
factor generated by $\delta$. Both tables are local
examples. No construction of a common ambient group is
intended or possible under the proposition.

The first model gives $96$ constructed pairs and $96$
total ordered central pairs with square $z$, and $240$
mixed assignments to $z$. The second gives three mixed
assignments to $\delta$. For the bounds the script uses
the proved upper estimate $30\cdot12$ instead of $240$.
It then rejects four changes by checking the precise
failure reason for a repeated basis vector, replacing
the marked product by $w_0$, omitting $z$ from the two
classes and including $\delta$ in both classes.
