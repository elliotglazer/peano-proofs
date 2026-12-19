# A numerical nonabelian example

A complete input and a tag-1 answer for a relabelled alternating group of degree five are stored in [A5/a5.json](A5/a5.json) and [A5/a5.b](A5/a5.b). This is an example of the input and output conventions of [v2 §§2–3](https://github.com/elliotglazer/peano-proofs/blob/public-v1.41.0/releases/cfsg-v2.0.0/cfsg.tex). The check is an exact integer computation. The tag-1 case has no MM0 proof here.

| Value | Storage | Size |
|---|---|---:|
| $n=60$ | `n` | 6 bits |
| $b$ | `a5.b`, unsigned big-endian | 74,835,297 bits |
| $c$ | `c_hex`, hexadecimal | 10,383 bits |
| $z$ | `answer_hex`, hexadecimal | 84,032 bits |

The SHA-256 hash of the 9,354,413 bytes of $b$ is `67fbd4539727f1b605037edd7824b01b1c63e3bb2b5d016f04b3ea86450bd4c3`. The answer is $P(1,P(5,P(60,P(B,C))))$ where $P(x,y)=(x+y)^2+x$. Its decoded list sends each input label to one even permutation in lexicographic order. All products use $(uv)(x)=u(v(x))$. The input numbering differs from the catalogue numbering. The first 60 rank cells, which the guard ignores, deliberately have out-of-range values.

## How to check it

The small tests need only Python. For the large computation install `gmpy2==2.2.1` in a local environment. This is used for fast integer arithmetic. The verifier reconstructs the 7,200 residues from $b,c$ without reference to the generator. It checks all group laws, the totality and descent of the required rank rows, the packed answer, the even permutations and all 3,600 products. The decoded fields in the JSON file are cross-checks only.

~~~sh
python -B packed.py --small
python -B packed.py --verify A5
python -B packed.py --generate regenerated --verify regenerated
~~~

The generation test compares the accelerated encoding against the simple one on 66 vectors. On another 15 small cases it compares the input check with the direct one. On the large instance it changes the identity entry, a single required rank entry, the stride, the packed number, two map entries, the degree and the tag. All seven invalid examples were rejected. The rank change adds the product of every modulus except the one at the selected cell. Thus every other cell remains unchanged.

## Fast construction of the single integer

[packed.py](packed.py) uses the exact list convention of [cyclic.py](cyclic.py). For $N$ values $v_1,\ldots,v_N$, let $c$ be a positive multiple of $\operatorname{lcm}(1,\ldots,N)$ greater than their maximum, $M_j=1+jc$, and $M=\prod_j M_j$. Distinct moduli are coprime since a common divisor divides the index difference and is coprime to $c$.

There is no need to invert a product of several million bits. With $W_j=M/M_j$, the identity $jM_k\equiv j-k\bmod M_j$ gives
$$
 j^{N-1}W_j\equiv (j-1)!\,(-1)^{N-j}(N-j)!\pmod {M_j}.
$$
Every prime factor on the right divides $c$, so that side is a unit. Multiply $v_jj^{N-1}$ by its inverse to obtain a coefficient $a_j$ modulo $M_j$. Then $\sum_j a_j W_j\bmod M$ is the required $b$. To combine the partial sums and products $(A,L)$ and $(B,R)$ use $(AR+BL,LR)$. A balanced tree implements this construction. Decoding uses a separately built tree of the moduli and reduces the input down that tree. The result at leaf $j$ is exactly $b\bmod M_j$.

The smaller certificate list in $z$ is constructed by ordinary sequential CRT. Acceptance comes from [catalogue.py](catalogue.py), which compares each labelled product against the actual candidate group. It does not require trusting the two-generator search that found the map.
