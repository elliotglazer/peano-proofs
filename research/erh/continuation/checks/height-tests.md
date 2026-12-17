# Finite checks for the height and parity arguments

## ER-HT01. Reproduction

The standalone [check_height.py](check_height.py) reproduces the six boxes and squared-norm calculation in [ER-PH09](plane-height.md#L141-L160). It also tests the two sampling issues in [ER-PH05](plane-height.md#L74-L93) with exact scalar examples. It uses Python 3.9 or later, only the standard library and no external inputs. All calculations use integers or rational numbers. From the directory containing `checks` run

```sh
python3 -I -B checks/check_height.py
```

I ran it on Python 3.9.6, including a repeat with `-OO`. Both runs exited successfully and gave identical output. A failed comparison raises an explicit exception even under optimization.

```text
Parity cuts passed 250 cases on 6 boxes.
Affine corrections passed all 65536 flip and sign pairs.
Squared norms gave input 217687216640, sum 7133174714859520, mean/input 1/2.
Row second moments gave 8 independent and 64 tied.
Consistent lifts gave 1 on 16 choices, truncation error <= 1803/65536.
Inconsistent lifts gave 6561/4096 in full and 103173/65536 truncated.
```

| Item | SHA-256 |
|---|---|
| [Program](check_height.py) | `a8ea17c48efed2c2a49ec978b08485ec905178eab8ab02b769dd20f71f5bb83e` |
| Output, 367 ASCII bytes with LF endings including the final newline | `91aa7d3b9f0e1d1b6a6dbe1bdfb3d12318ff5b874644ff28ed9eec3391728876` |
| [Height review](plane-height.md) | `d1846724124250c2f13c620760e6eca0bbf517c3beb4b3ba340104581ada8477` |
| [Plane and lift argument](../drafts/plane/lifts.tex#L699-L790) | `d7298815267cbfe6fcfd90f2011ddf94846f8e6152a1eae3c22adf486aadf0c4` |
| [Parity argument](../drafts/envelopes/envelopes-02.tex#L210-L414) | `5f72c5633ffdba2bc694e359766bf7bf8b0aadc8c78fe2e91115e0c6e6d28502` |

## ER-HT02. Cuts of the binary code

[The first calculation](check_height.py#L8-L119) takes the first $d$ points of $((0,0),(1,0),(0,1),(1,1))$ and one label on the zero-based indices $S$. In the box $Q=\{1,\ldots,R\}^d$, each copy $q$ has one binary variable. The check at $p=q+e_i$ uses the copy variable of $p-e_i$ for each kind $i\in S$ where that copy exists. Otherwise it adds a new external bit. Its row has one entry for each of these variables. Different lattice checks at a common projected site have separate rows.

| $d$ | $S$ | $R$ | Copies | Checks | External bits | Code dimension | Distinct sites | Cuts |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 3 | 3 | 3 | 0 | 0 | 1 | 8 |
| 2 | 0,1 | 2 | 4 | 7 | 6 | 3 | 3 | 20 |
| 3 | 0,1,2 | 2 | 8 | 19 | 33 | 22 | 8 | 44 |
| 4 | 0,3 | 2 | 16 | 28 | 24 | 12 | 10 | 54 |
| 4 | 0,1,2,3 | 2 | 16 | 47 | 124 | 93 | 14 | 66 |
| 3 | 0,1 | 3 | 27 | 42 | 30 | 15 | 12 | 58 |

For $s=|S|$, $M=R^d$ and $L$ checks the program verifies $L=M-R^{d-s}+sR^{d-1}$, full row rank of the binary matrix $A$, and rank $M$ of its copy columns. Hence projecting $\ker A$ to the external bits loses no information. Its dimension is $m=(s-1)(L-M)$. For a set $I$ of external slots, adjoining their coordinate rows to $A$ increases the rank by $\dim\pi_I C$ for the output code $C$, by rank-nullity.

The program uses the eight directions $(1,33),(1,-3),(1,2),(-4,1),(1,0),(0,1),(0,-1),(1,-1)$. For every distinct check height $r$ the high side uses strict inequality $>r$. Ties between kinds in the sweep are broken by the auxiliary direction $(1,33)$, leaving that cut unchanged. For the forward and reverse counts $h_+,h_-$ of high external nonpivots, the two projection dimensions were at least $h_+$ and $m-h_-$. Their sum minus $m$, the difference $h_+-h_-$ and the number of copies meeting both sides of the cut agreed in all 250 tests. The proof uses the lower inequality on generic cuts.

## ER-HT03. Affine corrections and norm averaging

[The second calculation](check_height.py#L122-L198) uses the two-site row with $M=4$, $L=7$. Number the eight internal slots $2q+i$ in lexicographic copy order with kind $i=0,1$. For all 256 slot assignments, the calculated map agrees with the explicit rule. The interior check equates bits 2 and 5 and the surviving boundary bits are $1,3,0,7,4,6$ in order. The diagonal input restricts both slots of each copy to the same bit, leaving 16 assignments. For each of 256 independent flip masks, eight survive and their distinct outputs form a translate of the original three-dimensional code.

After correcting the translation the map from output to surviving internal assignment is affine. Output bits $0,1,3$ are free. For each of the 256 sign masks, the program reconstructs the scalar sign and three one-bit signs using the zero vector and the three coordinate vectors in these free bits, then verifies the correction at every codeword. It thus tests all $2^{16}$ pairs explicitly.

A separate test on the whole input format sets $Y_x=(3x-5)+i(x^2-11)$ at each $0\le x<256$. For flips $\tau$ the addresses use $x\oplus\tau$. The sign $(-1)^{\sigma\cdot x}$ uses the original $x$. Contributions at a common output are summed before taking the squared modulus. The final output permutations and signs preserve that norm. At each fixed flip mask the total over signs equals 256 times the surviving input squared norm. Over all pairs the mean squared norm multiplier is exactly $1/2$, agreeing with $2^{L-2M}$. This checks the factor of one half when converting the exponent for the squared norm to a log norm.

## ER-HT04. Two failing lift conventions

[The last two calculations](check_height.py#L201-L235) separate two conditions in [the lift construction](../drafts/plane/lifts.tex#L711-L751).

1. In a row applied to eight unit coefficients, independently centered signs have second moment eight after summation. Tying all eight entries to the same sign gives 64. The program enumerates both possibilities over their full sample spaces. This tests the need to distinguish entry occurrences even at equal numerical values.
2. Take four scalar maps equal to one, $u=1/16$ and $L_i\in\{1-u,1+u\}$. For each of the 16 choices expand $\prod_i(L_i+(1-L_i))$ by subsets. Keeping every term gives one. Keeping at most one difference gives absolute error bounded by
   $$
   \sum_{j=2}^4\binom4j u^j(1+u)^{4-j}=\frac{1803}{65536}.
   $$
   The deliberately inconsistent variant uses $1+u$ for each positive lift and $1-u$ for the lift inside the corresponding difference. Its full expansion gives $(1+2u)^4=6561/4096$. The truncated result is $103173/65536$, with error strictly exceeding the preceding bound. Thus the sampled value of each occurrence must be retained through that term's algebraic expansion.

## ER-HT05. Limits of the test

The first two calculations check specific binary matrices, exact code correction and one input norm average. The last two use elementary examples of centering and cancellation. They do not construct lifts in a number field. The arbitrary-size code bound, integration over directions, tensor prices and compact selection, simultaneous ordinary and blocked square estimates, lattice rounding, trace and finite-place congruences, power limits and PA interpretation all require the mathematical arguments. No theorem relies on the program or on these finite outputs.

