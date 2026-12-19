# The degree-ten local model and its limits

There are two separate calculations here. The exact index 9 argument of [TenLocal](TenLocal.md) works from a supplied simple presentation witness. This note instead tests what is suggested by the ordinary tables for the named groups. Its results are conditional on those data and on the asserted interpretation of the subgroups. No assumption that the ambient group has a known name is made in TenLocal.

## 1. Two axes in the 8-letter fixed group

Let $S$ denote the simple group named HS and assume its two involution classes have centralizer orders 7680 and 2880, called $A$ and $B$ here. Suppose an outer involution $\tau$ has fixed subgroup $S_8$ with its natural letters. A transposition $b$ there is in $B$ since its centralizer on the letters has order 1440, not a divisor of 7680. A product of four transpositions is in $A$ since its centralizer has order 384, not dividing 2880. A double is a square in $A_8$ by taking a four-cycle on its support and one transposition disjoint from it. It belongs to $A$, since the class of centralizer 2880 has no square root. These assertions also follow on the input side from the direct calculation in TenLocal.

The indicated ordinary table of the cover $2.S$ has central involution $z$. The only class squaring to $z$ has centralizer 2880. Its image belongs to $B$. Indeed there are $88\,704\,000/2880=30\,800$ such roots and each involution in the image has two lifts. They give $15\,400$ distinct image elements, exactly the size of $B$. Thus in this cover transpositions have order-four lifts, and every involution in $A_8$ has involutory lifts. In particular the latter restriction splits by the [alternating-cover calculation](../standard/Covers.md). If the preimage of $A_8$ is not perfect, its terminal derived subgroup still maps onto $A_8$ and the same argument applies to that perfect subgroup.

One can also see the action on these lifts using the extension table, with the understanding that $2.S.2$ is the indicated double cover of $S.2$. The outer lifts in class 34 are involutions with centralizer order 80640. Their image must be in the outer class with centralizer 80640, by divisibility into centralizers. Its own centralizer has preimage of twice that size, so the commutator map on that centralizer into $\langle z\rangle$ is nontrivial. It vanishes on the distinguished outer involution itself and on $A_8$. Hence it is nontrivial on a transposition, inverting its order-four lift.

These observations explain why the required squares at a transposition cannot be ruled out by an assumption about the splitting over the alternating subgroup.

## 2. The thirty-two odd words

Assume $S$ now denotes the named HN group, and $X$ the extension HN.2, with one outer involution class $T$ at column 45 and two inner classes $Z,U$ at columns 2,3. Their centralizer orders in $X$ are respectively
$$
                 7\,257\,600,\qquad 354\,816\,000,\qquad 7\,372\,800 .
$$
Assume also $C_S(t)=S_{10}$ naturally for $t\in T$. For $w\in Z$ or $U$ the number of factorizations of $w$ into two members of $T$ equals the number of members of $T$ commuting with $w$. Indeed $xw$ is an involution exactly when $x$ commutes with $w$, for $x\in T$, and it is then outer. By the [ordinary class product calculation](../../FinalRank/02-projections.tex) the counts are
$$
  k(w)=\frac{|X|}{|C_X(t)|^2}
        \sum_\chi\frac{\chi(t)^2\chi(w)}{\chi(1)}
   =\begin{cases}79200 & w\in Z,\\8000&w\in U.\end{cases}
$$
The argument uses only the four indicated integer columns, including the identity. Counting commuting pairs instead at $t$ gives
$$
  |C_S(t)\cap w^X|=k(w)\frac{|C_X(t)|}{|C_X(w)|}
          =\begin{cases}1620 & w\in Z,\\7875&w\in U.\end{cases}
$$

The involution-class sizes in $S_{10}$ in order of increasing numbers of pairs are
$$
                 45,\quad630,\quad3150,\quad4725,\quad945 .
$$
The unique subset giving 1620 uses one, two and five flips. Three and four flips give the other class.

Use independent labels $t,p_1,\ldots,p_5$ with $p_i=t b_i$ for the five disjoint pair flips $b_i$ in $C_S(t)$. Thus all six labels are outer. Every odd word belongs to $T$, every word of weight two or six belongs to $Z$, and every word of weight four belongs to $U$. The product $t p_1\cdots p_5$ is of type $Z$. At a product $u$ of weight four the two kinds of odd word $q$ are distinguished by whether $u$ uses three or four pairs in the description at $q$. Their respective candidate commuting orbit sizes under $C_X(u)$ are
$$
 \frac{7\,372\,800}{2\cdot 2^3\cdot 3!\cdot4!}=3200,\qquad
 \frac{7\,372\,800}{2\cdot 2^4\cdot 4!\cdot2!}=4800.
$$
These sum to 8000 as required. In particular the quotient order compatible with an extraspecial normal group of order 512 at $u$ in this extension is $14400$.

## 3. Data and replay

The [conditional check](ten.py) uses [the exact archive and parsing conventions of SP-DATA](Sporadic.md#sp-data-pinned-inputs). From this directory run

~~~text
python -B -X utf8 ten.py path/to/ctbllib-1.3.11.tar.gz
~~~

[The output](ten.txt) gives the six order and involution lists and two class coefficients. The script checks the power maps and equations by the shared table reader. In the HN.2 row it reads ordinary integer values at exactly the columns $1,2,3,45$. A row given as a tensor product is evaluated there by multiplication. A Galois conjugate has the same integers. The script checks all sixteen column products against orthogonality, computes the two sums over the rationals, and tests all 32 subsets of the five symmetric-group class sizes. Three negative controls reject a deleted row, a changed integer and an impossible symmetric-group class union. No GAP statement or character-valued expression from the data files is executed.

| file | SHA-256 |
| --- | --- |
| ten.py | 262b3cdda85f35f50b6500b4a4db707fc5171ecbe3b060b2ff395a69ed52dca7 |
| ten.txt | 345e0a1cfd238f95f905a19b0584e03b6ad972b45543f448dc995852fd159b50 |

There is no claim here of a verification of the names, their covering maps, centralizer isomorphisms or source provenance. The computations test the proposed local model, including which type of inner element accounts for the weight-six word. The point of the direct argument in TenLocal is to avoid depending on those assumptions for the local enlargement actually needed.
