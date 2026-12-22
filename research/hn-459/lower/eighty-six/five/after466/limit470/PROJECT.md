# Euclidean and circular embeddings

This is the first certificate in [A bound on unit distances in sets of at most 86 points](../limit469/distances.tex). The conference crossing constant suffices to show that every set of $n\le86$ distinct points in the Euclidean plane determines at most $5n+40$ unit pairs. The [second certificate](../limit469/PROJECT.md) gains one pair by changing how arcs are chosen.

## Exact inputs and replay

Run from this directory with Python 3.12 and assertions enabled.

~~~text
python -B linecap.py line.txt
python -B ../limit469/controls.py
~~~

The first command uses [linecap.py](linecap.py) and [line.txt](line.txt) to check the interval inequalities of §5. The [recorded output](linecap.txt) covers the three special unit tests, reflected diagonal and limiting values at 0 and 2. The loop over all orders uses the journal bound. The line at order 86 includes the conference comparison. The [second command](../limit469/controls.py) checks the full conference calculation at all orders and both margins from the exact coefficients.

The verifier extends [the earlier implementation](https://github.com/elliotglazer/peano-proofs/blob/public-v1.46.0/research/hn-85/proof/dual85.py), SHA-256 9bbfaddec6b385076284695e5b8fc9a09593ebd26bbd034ba3626740ebb7ab16 after CRLF to LF conversion. It uses the frequencies $0$ and $191/50$, where the first squared distance is $r^2$, and angular modes one through five. Verification uses the Python standard library. [SHA256SUMS](SHA256SUMS) covers all other files here after the same conversion.

## Search record

The search used [fitextra.py](fitextra.py) and saved [this vector](new16-4.txt). For an optional numerical search with NumPy and SciPy use

~~~python
import fitextra
fitextra.solve(K=16, S=4, h=.2, M=471, angles=range(1,6),
               T=(0.,3.82), L0=(6.2,16.), filename='new-search.txt')
~~~

The solver can return different optimizers. Round each saved decimal to the nearest integer after multiplication by $10^7$, taking ties to even. The first seven integers are $10^7(A_1,A_2,B_1,\dots,B_5)$. Decrease the next two by 2600 and 1400. Use them with the next unchanged entry for the scaled $\gamma,\beta,\eta$. Group the remaining entries by sevens for the interpolation rows and the special row. The second command above checks the transformation exactly.

The [review](../limit469/REVIEW.md) records both computations and the two crossing results. At order 86 and 470 pairs the present certificate fails even against the journal constant.
