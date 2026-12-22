# Research record for the planar lower bound

This handoff covers the 468-pair estimate and the intermediate 86-point argument of `public-v1.49.0` and `hn-bounds-v1.4.0`. Start with the [article](../../releases/v1.49.0/double.pdf#page=45), [statement and checks](PROJECT.md) and [full reproduction instructions](CHECKS.md). The [previous research guide](../hn-86/RESEARCH.md) leads to the earlier manuscripts, constructions, discarded estimates and proof programs. All earlier tags retain their evidence.

## Improving the colouring estimate

The previous argument gave 466 pairs. The first improvement treats the event of a single active ray separately. The [working argument](../hn-459/lower/eighty-six/five/singlehit/single.tex), [notes](../hn-459/lower/eighty-six/five/singlehit/NOTES.md) and [check](../hn-459/lower/eighty-six/five/singlehit/PROJECT.md) give the intermediate bound of 467. The important correction to a tentative discretization is to take the left edge of a preceding occupied interval and the right edge of its successor. The final calculation uses a finer mesh.

The [second argument](../hn-459/lower/eighty-six/five/ordered/ordered.tex) takes the largest provable loss from competing chains at one end of a single base. One can use different competitors at different bases. A packing argument restricts the frequency of small losses. The [working notes](../hn-459/lower/eighty-six/five/ordered/NOTES.md) and [application inventory](../hn-459/lower/eighty-six/five/ordered/PROJECT.md) explain the two exceptional types on five chains. The [review](../hn-459/single/review468/REVIEW.md) gives a separate implementation of the recurrence and of the numerical estimates.

## Improving the extremal estimate

At order 86 the distance weights were changed to separate 473 unit pairs. The [development record](../hn-459/lower/eighty-six/five/edition149/NOTES.md) preserves the choices, [numerical search](../hn-459/lower/eighty-six/five/edition149/search86.py) and [exact verification](../hn-459/lower/eighty-six/five/edition149/cap86.py). The search suggested constants. The proof uses only checked inequalities on explicit rational data. The [author review](../hn-459/lower/eighty-six/five/edition149/REVIEW.md) and [second review](../hn-459/single/reviewcap86/REVIEW.md) cover the common text. A relaxation maximized at 87 does not give a vertex lower bound of 87.

## Revision and coverage

The [source](../hn-459/lower/eighty-six/five/edition149/lower.tex) is the working TeX. The [assembly](../hn-87/assemble.py) takes the colouring proof from it and uses a stronger three-point argument to bound the order. The original [assembly program at review](../hn-459/lower/eighty-six/five/assembly-before149.py) checked two drive prefixes. The [final program](../hn-459/lower/eighty-six/five/edition149/assemble.py) checks any drive prefix with either slash. This was the only change to the program. The assembly input recorded as `../../../../../edition148/tex/lower.tex` in the [review manifest](../hn-459/single/reviewcap86/ASSEMBLY.sha256) is the exact [published predecessor](../../releases/v1.48.0/lower.tex). The release checker uses these two explicit correspondences and checks the recorded hashes.

All files in the five mathematical manifests for this step are present with LF line endings. The earlier program was recovered and matched against its review hash. No listed mathematical original is missing or redacted. Search experiments outside the stated arguments are excluded from the claim. No formal verification is asserted.
