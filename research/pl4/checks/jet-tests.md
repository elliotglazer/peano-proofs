# P4-T05 · Finite jet and complete-boundary examples

These are small diagnostics for the arguments of `pin:main`, `cl:handle` and [P4-D18–D21](../notes/handle-program.md). Run from the project directory with Python 3.9+ and the standard library. The recorded run used Python 3.9.6.

```sh
python3 checks/check_jets.py > checks/check_jets.txt
LC_ALL=C shasum -a 256 checks/check_jets.py checks/check_jets.txt
```

| File | SHA-256 |
|---|---|
| [Program with all inputs](check_jets.py) | `cf9e949c5de139269a9c83d87bcd85075cb0e316ee3fb0b2ad0301ee954fdf38` |
| [Output](check_jets.txt) | `965dbe55e2503040e608d8541608af57e9132d10b2b0c937a77fe0e14ed0f666` |

All calculations use integers and rational numbers with exact arithmetic. The program uses a separate transcription of the formulas. It does not read the manuscript. A failed equality or an incorrect rank, including a rank in a negative control, raises an exception.

1. The four polygon series have constant terms $3^2,5^2,7^2,11^2$, first coefficient one and all further coefficients zero. The three bar triples and the two cable slots are in the order of `pin:triples` and `geo:matches`. The eleven matching equations on fifteen entries have rank eleven. Reusing the first coordinate as the third before matching incorrectly leaves rank ten. Through order eight, lift both signs of the commutator and both roots of the second equation of `pin:chart`, testing the original quadratic in the ring $\mathbb Q[r]/(r^2-\Delta_0)$. Here $\Delta_0$ is the constant discriminant of the second quadratic. The two tested series have difference $r$ times a unit. All twelve bar branches and both branches at six pants are checked, including the repeated values on the first pants.
2. The sample matrix of $\alpha^{aj}j^b$ for $-2\le a\le2,\ 0\le b\le4,\ 0\le j<25$ has rank $25$ at $\alpha=2$ and $10$ at the finite-order value $-1$. The Lie span test starts with $H,\operatorname{Ad}(B)H,\operatorname{Ad}(B^{-1})H,\ell H$ and closes under brackets until the dimension stabilizes at orders zero through six. With $\ell=u+u^2$ and three constant matrices $B$ including each single diagonal entry zero, all modes occur. Replacing $\ell$ by $u^2$ leaves only even modes. Using a matrix interchanging the two eigenlines restricts the span to the available $H$ directions. A triangular matrix also leaves a proper span. At order zero alone the missing first coefficient imposes no constraint.
3. For the order-one test use the action on $\mathfrak{sl}_2\oplus\mathbb Q$ of P4-D19. Take
   \[
   A=(\operatorname{diag}(2,1),\epsilon H),\qquad
   B=\left(\begin{pmatrix}0&1\\-1&3\end{pmatrix},0\right),
   \qquad \epsilon=0,1 .
   \]
   For each choice of retained cuffs compute the dimension of simultaneous solutions to $Av=v,\ Bw=w,\ BAs=s,\ v=s,\ w=As$, setting the missing inputs to zero. Among these sixteen cases only the complete boundary with constant transports gives a nonzero kernel. The detected dimension one is the extra invariant in this particular example.
4. For primitive slopes $a,b$ of absolute values at most five, up to simultaneous negation, use the shear minus the identity $(a,b)^{\rm t}(-b,a)$. Its square vanishes. The intersections of the fixed spaces have dimension zero for all $780$ independent pairs, including determinants through $41$, and dimension one in $40$ repeated-slope controls.

The numerical assignments are algebraic and so cannot replace the generic point in the proof. The tests supply no universal interpolation, flatness or representation assertion, do not identify an actual nonzero coefficient of the graph filtration, and are not used as premises.

