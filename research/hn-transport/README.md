# Computing a displacement weight

[Angular transport](../../releases/v1.14.0/transport.pdf), §§7.4–7.5, defines the integers in the five-label certificate. The [program](../../scripts/hn_transport.py) computes a single such integer or a small sample. Use standard Python 3.11 or later from the repository root.

Let $u=2^t$, $p=2^{25}u^2$ and $D'=2^{22}pu$. The original angular transport paper uses $t=386391$, the default. The [angular bands paper](../../releases/v1.16.0/bands.pdf) uses $t=259025$. The field called `D` under `log2` is the logarithm of $D'$ and `cells` gives the logarithm of $(8192p)^2$. The quantity $B$ in that header is the parameter in the [reflection argument](../../releases/v1.11.0/reflection.pdf). The $B$ in a ray entry is the limiting rational in Corollary 13.

For a displacement $w=(x,y)$ in grid steps, the result means

$$m_w=\mathtt{mantissa}\, 2^{\mathtt{shift\_bits}}.$$

The unordered pair at displacement $w/p$ has weight $2m_w/(D'p^2)$. In the ordered matrix both entries equal $4m_w/(5D'p^2)$. Ignore pairs that leave the square. A grid displacement with positive weight may have length different from one. The exact unit edges are constructed later by the [transfer theorem](../../verification/reflection.md).

## The angular bands estimate

~~~sh
python scripts/hn_transport.py --power 259025 --sample --expand --replay research/hn-transport/bands.json
python scripts/hn_transport.py --power 259025 --column 1 2 0 1 0 --exact
python scripts/check_hn_bands.py
~~~

For [Theorem 1 and Corollary 2](../../releases/v1.16.0/bands.tex) the integral exponent is 258999. Dividing by the area $2^{26}$ gives $u=2^{259025}$. Thus $p=2^{518075}$, $D'=2^{777122}$, and there are $2^{1036176}$ sites. In the [sample](bands.json) the short coordinate $p/2$ with the nearest positive ordinate gives $m_w=9816570\cdot2^{259021}$. This is a 259,045-bit integer. The second column uses $3p/5$ rounded to the nearest integer and agrees with the ray $(3,4)/5$. Both integer calculations and the previous sample can be replayed from this directory's two JSON records.

Use the same power argument with the ray and column commands below to select this bound. The generic integer input to the direct calculation is $u$ itself. [Proof and computation records](../../verification/bands.md) explain which steps depend on the paper.

## Direct calculation

```sh
python scripts/hn_transport.py --weight 1 33554432 0
python scripts/hn_transport.py --weight 3 0 0x12000000
```

The three inputs are $u,x,y$ with $u$ any positive integer. Binary and hexadecimal strings with the usual prefixes are accepted. For very large values use the Python function `direct(u, x, y)` with integer arguments to avoid command-line size limits. It returns a pair of integers. The interval test uses 56 and then 112 binary places for the affine coefficients. A decision requires agreement at both ends of an enclosing interval. If either trial is inconclusive the next calculation uses more precision, ending with the full rational formula.

## Reading one column

```sh
python scripts/hn_transport.py --column 1 2 0 1 0
python scripts/hn_transport.py --column 3 5 0 1 0
python scripts/hn_transport.py --column 1 2 0 1 0 --exact
```

Arguments are $A,Q,j,\sigma,s$. Require $Q>0$ and $4|A|\le3Q$. Set $x$ to the nearest integer to $pA/Q$, breaking ties upward. Take the nearest integer to $\sqrt{p^2-x^2}$ and add $j\in\{-2,-1,0,1,2\}$ to get $y$. Choose $\sigma=1$ or $-1$ and use $(x,\sigma y)$ for $s=0$ or $(\sigma y,x)$ for $s=1$. The program includes hashes of the full signed step and weight, with sign recorded separately. The `--exact` option skips both interval trials. Both routes compute the same integer.

To enumerate the shell at fixed $p$, set $Q=p$ and run through each integer $A$ in the allowed interval and each choice of the three remaining parameters. Take only records with `kept_slot` true. This removes out-of-shell displacements, out-of-range coordinates, reversed sizes and repeated diagonal entries. The weight is evaluated for the displayed step even when its slot is omitted from that enumeration. In particular a noncanonical slot can have a nonzero weight.

For the first command $x=p/2$ and $y$ is the nearest integer to $p\sqrt3/2$. At the default power the result is $9809406\cdot2^{386387}$. The second command gives $9024208\cdot2^{386387}$. Each has 386,411 bits. The second direction also occurs in the ray calculation below.

## Rational directions and replay

```sh
python scripts/hn_transport.py --ray 3 4 5 0 0
python scripts/hn_transport.py --ray 3 4 5 0 0 --power 3 --expand
python scripts/hn_transport.py --sample --expand --replay research/hn-transport/sample.json
python scripts/check_hn_transport.py
python -m unittest discover -s scripts -p test_hn_transport.py -v
```

The first three ray integers give a primitive direction $(a,b)/q$ with $q>0$ and $a^2+b^2=q^2$. The last two translate the nearest grid step by integers. The residual from $p(a,b)/q$ must have norm at most two. When the tests of Corollary 13 hold the program uses the strict binary predecessor. For smaller powers it can apply the general calculation. The threshold in `valid_from_power` is for the **displayed residual**. The residual itself may change with $t$. The `--power` option accepts a nonnegative integer for ray, column and sample calculations.

The [record](sample.json) gives ten ray entries and two column entries, one reached by both routes. For the recorded ray calculations `--expand` constructs the two integer coordinates and the integer numerator before hashing. Without it the ray calculations can use the compact description alone. The column method always constructs the coordinates. Each digest is SHA-256 of the shortest nonempty big-endian byte string for the absolute value, using one zero byte for zero. Sign and bit length are recorded separately. Replay rejects duplicate keys and compares all fields. No calculation here enumerates all colourings, lists the entire certificate or expands the final graphs. See the [verification record](../../verification/transport.md) for the universal proof and the roles of the tests.
