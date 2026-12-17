# The prime table, the certificate and the join at $2^{26}$

[Brief](PROJECT.md) · [Historical controls and sources](history.md) · [Analytic applications and audit](analytic.md) · [Files](files.sha256)

## TG-PC01. Release inputs and reproduction

The [v1.28.0 paper](../../../../releases/v1.28.0/goldbach-isigma1.tex) of 17 December 2026 has SHA-256 `e3ef0ac0feb135684e9a767702bbfed74e769232378a65360c3e73760127e524`. The [printed finite section](primary.tex) has SHA-256 `8c9302706d7bf48ae2ae45eac34c75438b3abb5c901b90183dcdbaf47940eee8`. I checked its exact inclusion, its number of consumed bits and the coverage asserted at paper lines 189–252. The input to the direct calculation is the hexadecimal integer at lines 212–224 and the explicitly given parameters. The direct verification requires no prior search.

Run the following here with the manuscript in the named location. The first command with `primary.tex` as input instead gives the same finite result. No build step is needed.

```sh
paper=../../../../releases/v1.28.0/goldbach-isigma1.tex
python3 -I -B checks/single.py "$paper" --controls | cmp - results/single.out
python3 -I -B checks/join.py "$paper" | cmp - results/join.out
LC_ALL=C shasum -a 256 -c files.sha256
```

The [direct check](checks/single.py) produced [the recorded output](results/single.out). The [joined proof check](checks/join.py) produced [the numerical comparisons](results/join.out). The latter checks both TeX fragments in the source, the printed integer against the [original hit word](../odd-finite/compact/certificate.hex), and the scales, table entries and comparisons in [TG-PC09](analytic.md). The finite check itself needs only Python's standard library. Optional discovery and earlier calculations are below. I used CPython 3.9.6 on arm64. The calculations use unbounded integers and exact rational bounds. As practical reproductions they depend on the interpreter, libraries and machine. They are specifications and checks of bounded arithmetic assertions. No proof step invokes general soundness of the program or a floating-point error model.

## TG-PC02. One greatest common divisor

The $4096$-bit word $P$ starts with all positions except zero set. Position $j$ stands for $2j+1$. Removing positions $(d^2-1)/2+kd$ for odd $3\le d\le89$ removes only composites, and every odd composite through $8191$ has such a least divisor. This includes the squares at the first position of each progression. The resulting set has $1027$ elements. Write $M$ for the product of those primes. The prime $2$ is handled separately. Let $X=2^{26}-1$, $W=7560$, $H=120120$ and $B=16W=120960$.

When $P$ is shifted left by $(p-1)/2$, a set bit $j$ gives $p+(2j-p+2)=2j+2$. The $39$ odd primes through $173$ provide all $2\le j\le3779$, hence $6,8,\ldots,W$. Include $4=2+2$. Read the certificate one bit at a time, least significant first. Start each successive row with its least offset and consume one bit per offset, skipping zeros. Offsets are positive. The coprimality filters reduce to divisibility tests at $2,3,5,7$ for $W$ and also $11,13$ for $H$.

For rows $1\le i\le15$, there are $107$ possible offsets $a\le463$. At each one-bit keep $iW-a$ and take the union with $P$ shifted right by $(a+1)/2$. At position $k-1$ this reads the prime bit for $2k+a\le8023$. Together they give $iW+2k$. Stop that row as soon as the low $3780$ positions are set. All rows succeed, using $1321$ bits and $526$ shifts. Their final offsets are

$$
 317,\ 299,\ 401,\ 319,\ 463,\ 407,\ 359,\ 391,\ 361,\ 389,\ 433,\ 439,\ 421,\ 451,\ 289.
$$

For $1\le i\le558$, use the $22$ possible offsets $a\le103$ coprime to $H$. At the first one-bit keep $iH+a$ and stop the row. All succeed, using the other $1831$ bits. There are $34$ retained entries in the first auxiliary row, each with a prime bit in $P$. Every other entry is odd and in $(8191,X]$. Their $1050$-factor product has $21459$ bits and $M$ has $11634$ bits. The single gcd is one, by $6773$ Euclidean divisions in [the direct implementation](checks/single.py). This proves primality of every retained entry, since $\lfloor\sqrt X\rfloor=8191$. No assertion of compositeness of a skipped entry is needed. The bit count measures the certificate. It does not bound the product length, the memory requirement or the number of elementary machine operations.

The even sums cover $[4,B]$ at step two. Prepend $3$ to the second list to obtain $559$ increasing primes. Each contributes the odd interval $[p+4,p+B]$. If consecutive primes differ by at most $B-2$ the next starting point is at most two above the previous ending point. Here the largest gap is $120222\le B-2$ and the last prime $67026961$ leaves $81902\in[4,B]$. Thus the first target is $7$, the last is reached, and there is no missing odd number between. This proves every one of the $33\,554\,429$ required odd cases by interval induction without expanding their triples. It is exactly the assertion used in the small-input branch of Theorem 1.1.

All loop limits are fixed integers. Shifts are multiplication or quotient by powers of two and individual bits are remainders modulo two. A prefix induction verifies which bits have been cleared and which translates have been covered. Products, Euclidean division and the finite evaluation trace use the paper's elementary primitive recursions. The product of the large factors is below $2^{26\cdot1050}$. These operations on numerals give a closed verification in $I\Sigma_1$ and can also be evaluated by defining equations in primitive recursive arithmetic.

## TG-PC03. Adverse tests

The direct verifier accepts the printed word with all the claimed counts, sizes and interval joins. In the same invocation it rejects these five changes with the indicated failing check.

| Change, using zero-based bit positions | Detected by |
| --- | --- |
| Set the bit at position $3$ | The first auxiliary row contains a composite |
| Clear positions below $1321$ | An even row remains incomplete |
| Clear positions from $1321$ up | A translated interval has no anchor |
| Append a high one-bit | Wrong total consumption |
| Toggle bits $1321,1322$ | Nonunit gcd |

The last case preserves both scan counts and all interval joins. The first large anchor becomes $120137=19\cdot6323$ and the next row consumes one bit less. Checking geometry alone would accept the corrupted choice. The parser requires exactly one designated §2 and one integer block of the prescribed dimensions within its proof. The arithmetic checker verifies the data and uses the specified parameters directly. Binding the entire text and its parameters to the exact version is done separately by TG-PC09.

## TG-PC04. Discovery and an expanded witness

[Generation](checks/record.py) · [Witness](results/trace.json) · [Independent check](checks/verify.py) · [Results](results/trace.out)

```sh
python3 -I -B checks/record.py | cmp - results/trace.json
python3 -I -B checks/verify.py results/trace.json --controls | cmp - results/trace.out
```

The generator uses $1321$ and $1831$ candidate gcds for the two successive lists. In the first list it tests against the product of the $68$ odd primes through $347=\lfloor\sqrt B\rfloor$. These candidates all exceed $347$. Testing them all against $M$ would discard the legitimate small primes of the first row. In the second list the generator tests against $M$. The geometric sum for the sieve mask is given in [TG-CP01](../odd-finite/compact/README.md). This is the historical search, separate from the single product test in the proof.

The canonical ASCII JSON with terminal line feed has $4797$ bytes, SHA-256 `0aac564dfa01c94cbbe43da0275a45d9765b6d3e6df0b521f6423dd58ac3dec5`. It contains the format identifier, four fixed parameters, hexadecimal sieve, initial prime list, fifteen lists of selected offsets, 558 final offsets and two trial counts. The validator recomputes primality by direct division through the integer square root and tests even sums by sets of actual additions. It also checks the generator's prefix choices, completion on the last shift of each row and all interval joins, independently of the bit-shift and gcd calculations. The [archive comparison](replay.py) expands the selected offsets into the hit string, ordering one bit per coprime candidate, and verifies that all $3152$ bits, including $1084$ ones, give the integer printed in both the earlier [certificate fragment](../odd-finite/compact/single.tex) and the [release proof](primary.tex).

The [sixteen deliberate errors](results/trace.out) test the canonical format, coverage, primality, counts and interval arithmetic. In particular loss of the last initial shift leaves $7426$, omitting offset $463$ leaves $44788$, and using the maximum gap itself as the even bound loses $36276345$. Omitting the initial anchor loses $7$. A late or reordered successful list may fail the canonical trace check even if it would yield a different proof of coverage. I make no minimality claim for the word or the cover. The [historical ledger](history.md) distinguishes the other checked computations and preserves contrary results.
