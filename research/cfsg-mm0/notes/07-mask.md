# From a syntax check to a proof about masks

A check that a formula is bounded says nothing about what it implies. The next experiment starts with the very same formula $A=\mathsf{In}(n,b,c)$ in [the first file](../proof/finite.mm0) and proves a direction of the simplicity test. This is a theorem with parameters, before any concrete group is given.

Write $L(x)$ for reading a 1 from the cell at $x$ of a second code, using the [same definition of read](../parts/02-arithmetic.tex). Let $C$ include $A$, $L(0)$, closure under products, closure under conjugates ($ga'=ag$ and $L(a)$ give $L(a')$), and $k<n$ with $0<k$ and $L(k)$. With variables $h,r$ local, induct on

$$
P(i)=\big[C\ \longrightarrow\ \forall h<n\ \forall r<i\ (R(k,h,r)\longrightarrow L(h))\big].
$$

An initial sketch used the predecessor condition again in the step, followed by an immediate appeal to the previous rank bound. But the rank at $h$ in the induction statement and the new existential witness need not be syntactically identical. The [additional theorem](../proof/rank.mm0) $\mathtt{cellUnique}$ proves that two successful reads at the same modulus have equal values. Comparing the supplied quotients $p,q$ resolves this. If $p<q$ then $pm+r<pm+m=(p+1)m\le qm\le qm+t$, impossible. If $p=q$, commute the two sums and use the already checked $\mathtt{cancelRight}$. The argument also works at zero modulus since the strict remainder bound cannot hold.

At $h=0$ transport $L(0)$ along the equality. At positive $h$, the two ranks at $h$ are equal, so a predecessor rank $s<r<i+1$ lies below $i$. Use the induction hypothesis on the predecessor. Use closure under conjugates and then closure under products, in that order. Instantiate $P(n)$, obtaining the necessary $r<n$ from the last input clause if $h$ is positive. Generalize over $h$, then discharge the choice of $k$ from $\exists k<n\ (0<k\land L(k))$. The resulting implication has no external theorem hypotheses.

[The generator](../proof/rank.py) elaborates substitutions as two more syntax judgements and proves each relevant side condition structurally. This avoids adding special-purpose axioms for arrays or groups. The original guard and the membership test remain expanded terms. The [cost record](../proof/rank.txt) was made with the ordinary verifier, including the parser. Its tests challenge the substitution dependencies, induction guard, rank comparison, conclusion, and remainder application. A successful run checks those statements relative to the declared rules. Correctness of the rules and the identification with the paper statement remain separate author checks.

This experiment proves the normal-mask consequence. It does not construct ranks, verify an encoding for arbitrary subgroups, or prove the group laws from the successful input in MM0. Those are still paper arguments. Encoding a particular supplied mask by zeros and ones uses the finite remainder construction.
