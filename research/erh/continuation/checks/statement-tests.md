# ER-ST09. Direct replay of the additional zero-test examples

Run the following from the continuation directory with Python 3.9 or later.

```sh
python3 -B -E -X utf8 checks/check_statement.py
```

The [program](check_statement.py) contains the inputs from [ER-ST07](statement-referee.md) and locates [check_zero.py](check_zero.py) beside itself. It checks that file's digest before loading the exact arithmetic helpers. The only other dependency is the Python standard library. I reproduced the same output on CPython 3.9.6 and 3.12.14 from both the continuation and checks directories. From the latter use `check_statement.py` without the directory prefix. The first four lines reproduce ER-ST07. The remaining lines report the effect of deliberately counting in the smaller order and the scope of the exercise.

```text
Index-six presentation 144 4 6 (1, 1, 0, 1, 2, 0, 0, 1, 1, 2, 0, 0, 2, 0, 0, 1)
Polynomial controls 4
Strict disks and tangent rejections 4 4
Synthetic comparisons passed
Index-three ideals in order and ring 1 0
Using the order raises w_0 by 31943/86400 and multiplies B by 36
Finite examples only. No universal rejection is checked.
```

| Item | SHA-256 |
|---|---|
| [Original review](statement-referee.md) | `01400038b1b9ae5ddadab7740bcfc7fac3e6b5bb144ac6a5f1d8903a8456c27a` |
| [Helper program](check_zero.py) | `efa455d4f79d1888412deb1f74260655344fcdc37c61beca5e8b7e80f55548a1` |
| [Replay program](check_statement.py) | `636d048d0cd8fa3c33d7adf6cb7d1365e1c04465b2f3b13e863dd30dbaa41db8` |
| First four output lines, UTF-8 with LF endings | `3d2bc4d8d9af639ed047ffed2cac66d48a4a424d5f6574ecdbd938f4cf5c7237` |
| Complete output, UTF-8 with LF endings | `056e3caca6d5d3ec13492c91bfb4745256f219d8afc4f936a8515576d203d752` |

## The effect of using the power order

For the record $f=t^2+36$, $T=0$, $a=3/4$, $r=1/8$, $J=k=U=V=1$, $L=2$, lines 18–48 compare the power order $A=\mathbb Z[6i]$ with $\mathcal O_K=\mathbb Z[i]$. The six integral cosets in the power coordinates are $(0,24j)/144$ for $0\le j<6$. The absolute discriminants are $144$ and $4$. An ideal of index three gives a quotient isomorphic to $\mathbb F_3$. Its kernel corresponds to a root modulo three of the defining polynomial for that order. There is one such root for $t^2+36$ and none for $t^2+1$. The wrong coefficient $a_3=1$ in place of zero would add $1/9$ to $w_0$ by itself.

The program also checks all indices through $L^4=16$ by separate quadratic divisibility tests. In the order with basis $(1,t)$ and $t^2=-c$, a triangular index-$n$ lattice has rows $(u,v),(0,w)$ with $uw=n$, $u,w>0$ and $0\le v<w$. Multiplication by $t$ sends them to $(-cv,u)$ and $(-cw,0)$. Triangular division puts both images in the lattice exactly when
$$
 u\mid cv,\qquad u\mid cw,\qquad n\mid u^2+cv^2 .
$$
Thus the search over divisors $u$ and residues $v$ at $c=36,1$ checks both lists independently of the subgroup stability routine. The ideal counts in $A$ are
$$
 (1,1,1,3,2,1,0,3,4,2,0,3,2,0,2,3).
$$
The counts in the integer ring are printed in the first output line. Since $T=0$, the truncated $w_0$ in the [number sentence](../drafts/statement/precision.tex) is $\sum_{n\le16}a_n/n^2$. Using the power order throughout would increase it from $25515617/17521920$ by $31943/86400$. Substituting the power-order discriminant would also raise $B$ from $12348$ to $444528$, multiplying the analytic tail allowance by $36$. These errors do not amount to a common rescaling of the strict comparison.

## What the other controls check

* Lines 51–56 require $t$ and $t^5-2$ to be irreducible and reject $t(t-1)(t-2)(t-3)$ and $(t^2+2)^2$. The latter cases test many vanishing samples and a repeated factor without a rational root.
* Lines 59–72 test only record syntax at $T=-2^{25}$. Put $h=2^{-25}$. At $a=h,1-h,1/2+h,1/2-h$ the radius $h/2$ is allowed and the radius $h$ reaches a forbidden line. Successful decoding makes no assertion about a zero.
* Lines 75–88 use synthetic Taylor coefficients with $r=1/32$. Shifting $(3-4i)z^4+z^5$ by $r/64$ preserves strict dominance for index four with allowance $r^4$ and fails for index three. For $z^2-c$ with allowance zero, index two passes at $c=r^2/4$, fails at exact equality $c=r^2$ and fails at $c=4r^2$. The first disk contains two distinct simple zeros. The test certifies a total count with multiplicity.

These are finite diagnostics using the interpreter and its arithmetic library. They neither establish universal rejection nor certify a zeta zero. The proof of the [field-by-field equivalence](../drafts/zero/precision.tex) and the comparison in §15 use no computational output here.

