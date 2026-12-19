# Exact comparison at index 13

**Theorem.** The group $P=P_{13}$ on the 34 literal words is simple
of order $448345497600$. No order theorem about a named group is needed.

## U1. Nested actions

In [suz.mjs](suz.mjs) each generator has its positive square listed.
The two inverse letters become positive by [A1](Cosets.md). Write
$H=\langle a,b,c,d,e,f\rangle$ and $K=\langle a,b,c,d,e\rangle$
in $P$. Use the following A1 upper bounds.

| Alphabet | Subgroup alphabet | Allocated | Live |
|---|---|---:|---:|
| abde | empty | 60 | 60 |
| abcde | abde | 17494 | 10080 |
| abcdef | abcde | 1396 | 416 |
| abcdefg | abcdef | 5923 | 1782 |

Thus $|K|\le604800$, $|H|\le251596800$ and $|P|\le448345497600$.
The choice of the first alphabet matters. The alternate chain through
$abc$ gives upper factors 120 and 10080 on the first two steps, which
would leave a factor two.

Check all signed permutations of the 1782-label table by [A2](Cosets.md).
Use this one action throughout. It is transitive. The subgroup $H$
fixes 0, its orbits having least points and sizes
$(0,1),(1,1365),(47,416)$. Take the orbit of 47 of length 416. It
contains 995, fixed by $K$. On these 416 points the three $K$-orbit
lengths are $1,100,315$, with 47 in the orbit of length 100.
Number this 100-point orbit from 0 by starting at 47 and taking
closure by the five letters in order, appending new images to the
list as each point is processed in turn.

On these 100 points the following seven words in $K$ fix 0.

~~~text
dedcdcededcdedaba
ababedadebaba
abdedcbabdecdbcde
edcbdcedcdecdbcde
c
adedcbadcdecdabcdeda
edcbdcedadecdbcde
~~~

Closure of the ordered tuple $(0,1,2,3)$ under the seven words
gives 6048 distinct tuples. Their point orbits have least points and
lengths $(0,1),(1,63),(3,36)$. Thus the image of $K$ on the 100
points has order at least $100\cdot6048=604800$. The image of $H$
on 416 points contains this subgroup in the stabilizer of 995, and
the image of $P$ on 1782 points contains the image of $H$ in the
stabilizer of 0. Consequently equality holds in all three bounds.
Each of these actions is faithful, with the stated subgroup equal
to the corresponding full stabilizer, including the seven words
at the last point.

## U2. Simplicity

The three actions are primitive, since in each case 1 plus either
one of the two nontrivial subdegrees fails to divide the degree.
The normal orbits would give a block system, so every nontrivial
normal subgroup of the acting group is transitive in that action.

Let $1\ne N\triangleleft K$. Then $[K:N]$ divides 6048 and the
image of $ab$ in $K/N$ is trivial since $(ab)^5$ is a relator.
Adding $ab$ to the five-letter presentation reduces the order bound
to one by A1, allocating 19 labels over the empty subgroup. Hence
$K$ is simple.

If $1\ne N\triangleleft H$, transitivity gives $H=NK$ and
$N\cap K$ is normal in $K$. If this intersection is trivial, $N$
is regular of order $416=2^5\cdot13$. Conjugation by $K$ on its
nonidentity elements then has two orbits of lengths 100 and 315.
There are elements of orders 2 and 13. All elements of order 13
must therefore comprise one orbit. Their number is divisible by
12, by partition into the nonidentity subsets of the cyclic
subgroups of order 13. Neither possible length is divisible by 12.
Thus $N\cap K=K$ and $N=H$.

Finally any nontrivial normal subgroup of $P$ is transitive on the
1782 points. If regular it would have order $1782=2\cdot3^4\cdot11$
and at least three different nontrivial element orders. This is
impossible with two nontrivial $H$-orbits. By simplicity of $H$ the
normal subgroup contains $H$ and is all of $P$.

Use [L2–L4](Catalogue.md) for output from any nontrivial generating
tuple on the original table. On input this proof also supplies
the exact numerical assertion used in
[47 §4](../../HighRank/projective/47-lines.md). No computation of
the earlier 135135-element orbit on ternary matrices is needed for
that assertion.
