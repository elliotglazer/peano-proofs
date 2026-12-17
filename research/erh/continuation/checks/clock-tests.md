# Integer diagnostics for the clock

## CT01. Reproduction and scope

The calculation illustrates the factor ordering, the marked pad mask and the grouped signed expansion in [the mathematical notes](../notes/digit-audit.md), SHA-256 `1c0ce07be10ed9ade729b675307a2bf17b5ff23f46bae5c1d9e663320e6800c7`. It is a finite diagnostic. No mathematical claim in the paper depends on the program, its outputs or the cases tested.

The only input is [check_clock.py](check_clock.py), SHA-256 `dff4547cb155bc563282951f2d751fcb4315c99e38544376f89ff80075b61524`. It uses Python's standard library, 3 by 3 integer matrices and integer arithmetic throughout. With Python 3.9.6 in the directory containing `checks`, run

```sh
python3 -I -B checks/check_clock.py
```

The command completed successfully with these five lines of standard output, including a final newline. The SHA-256 of that output is `ecb3f6021c9c46cac7068ff77388e53042220dedaf6da5c5595bdf6b0ce86f23`.

```text
Ordered factorization vs grouped recurrence: 162 matches
Window on MM and MH: H. On HM, HH and MH with wrong inverse order: 0.
m=1, B=1: 24 groups, identity exact, correction[2,0]=-3
m=1, B=2: 288 groups, identity exact, correction[2,0]=-35
m=2, B=1: 160 groups, identity exact, correction[2,0]=17
```

Repeating with the added flag `-OO` gave the same five lines. An unexpected matrix raises an exception explicitly, independently of Python assertion settings.

## CT02. Distinct-slot calculation and grouping

For an ordered word of matrices the reference calculation treats each occurrence as a distinct slot. It recursively subtracts all assignments of slots among the high, middle and low factors using at least two factors. Projecting the remainder by total displacement gives the three degree coefficients. Inverting the middle factor by summing over all binary subdivisions with nonempty left part gives the reference window.

The second calculation works with multiplicities. Its two fast factors use inverse ordered products and one threshold projection at a time. Each subdivision of a count vector carries a product of binomial coefficients. The coefficient of $U_a F(b)$ is compared with the first calculation for three time lists, two alphabets and $3^3$ count patterns per pair. The inputs include noncommuting letters and blocks exactly on the cutoff. Every tested coefficient agreed. Both methods share only elementary matrix operations and the inclusive lower comparison for the fast part.

## CT03. Failing alternatives

With time and thresholds doubled relative to the three-cell example in the notes, the times are $0,1,5$ and the window is $[2,4)$. The first mask retaining displacements at least two sends $M=S+H$ to $H$, in the notation of the notes. Only the masked *rightmost* occurrence in the product $MM$ preserves the desired coefficient $H$. The reference checks that switching the two factors or masking both gives zero. A deliberately incorrect variant of the count recurrence uses the forward order for the mixed coefficient of the reciprocal series. The answer becomes zero on $MH$ as predicted, while the reference gives $H\ne0$.

## CT04. Combined bit calculation

For the small pairs $(m,B)$ shown in the output, put $k=4mB$, $D=2mB$. Use times $0,10,110$ and thresholds $1,100$ after scaling displacements by $10qk$. The span is less than $100D$. Use an idempotent with all rows $(1,1,-1)$ and pad matrices $I+(j+1)M$, $0\le j<B$. The corresponding low matrices are the pads plus $M$, and all the unmasked letters commute. The polynomial, slow, upper and middle coefficients are calculated as in the notes. Each group fixes the total fast degree, the upper degree and all pad counts. The two possible trailing terms are combined. The counts reported include zero contributions.

For each correction group the program selects the first available pad index, moves one occurrence last, masks it and compares against the unprojected window. Every comparison agreed. In each case the slow, Keep and correction matrices summed to $M$ and the correction was nonzero. These small cases exercise only the algebra. They make no assertion about valid asymptotic choices of $m,B$, ideal lattices, angular geometry, operator spectra, tensor prices or the universal PA theorem.

