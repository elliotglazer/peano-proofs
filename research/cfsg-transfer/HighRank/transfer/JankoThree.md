# A Sylow centralizer at the literal index 7

**Theorem.** Let $P$ be the presentation at zero-based index 7 in the [numerical catalogue](../../Shared/catalogue_data/words.json). Then $P$ is nonabelian simple of order $50\,232\,960$. There is a Sylow two-group $S$ with $Z(S)=\langle a\rangle$ of order two, where $a$ is the first letter. Its centralizer $C=C_P(a)$ is perfect of order $1920$, with normal extraspecial subgroup $E$ of order $32$, $C_C(E)=Z(E)=\langle a\rangle$ and $C/E\simeq A_5$. In particular $N_P(Z(S))$ is nonsolvable. The assertion about a characteristic Sylow normalizer is often all that is needed.

No identification of an arbitrary group from order or involution data is asserted here. We work directly with the specified group. See [Presentations §§1–3](Presentations.md) for the signed words, the upper-bound argument and its other applications.

## 1. A pair that determines all elements

Use $X^g=g^{-1}Xg$. Write $B=b^{-1}$. The relators include $a^2,b^3,(ab)^{19}$. The calculation over $U=\langle ab\rangle$ in [cosets.mjs](cosets.mjs) uses 112 scan words, 3670476 allocated labels and 2643840 live labels. This proves
$$
                     [P:U]\le n=2643840,\qquad |P|\le19n.
$$
Independently use the compacted rows as a proposed right action. Number the live labels from zero in increasing order. For each live label take its $a$-edge and successor under $b$, in both cases passing to the live representative and using that new numbering. Check all images are in range, $a^2=b^3=1$ and every literal word fixes every point. For the last test take successive intervals of at most $32768$ starting points, initialize a list to those points, and replace each current image by its next letter image. Compare with the starting list. The inverse letters use $a$ and $b^2$. Closing the orbit of zero gives all $n$ points.

Here $ab$ fixes $0$ and sends $1$ to $4$. Its order therefore equals the prime $19$. This proves $|P|\ge19n$ and the stabilizer of $0$ is $U$. Its subgroup fixing $1$ is trivial. Consequently two words are equal in $P$ exactly when they send the ordered pair $(0,1)$ to the same pair. This is the only equality test needed in the remaining computations. Encode $(r,s)$ by $nr+s$ below $n^2<2^{53}$, so the integer code and the updates are exact in the program. Taking the floor after division by $n$ also recovers $r$, since the possible nonzero distance from the next integer is at least $1/n$ and the spacing at this magnitude is at most $2^{-31}$.

## 2. A perfect centralizer

Use these literal words, with capital $B$ as above.
~~~text
x = aBabaBaBababaBabaBabaBaBababaBabaBabaBaBa
y = aBabaBabaBabaBabaBa
~~~
In words on $x,y$ write $X=x^{-1}$ and $Y=y^{-1}$. In the previous test $y^3=a$ and $xa=ax$. Generate a subgroup by beginning at the identity pair and closing under right multiplication by each word in the generating list. Keep the first word for each new pair. The [verification](janko3.mjs) gives
$$
\begin{array}{c|r}
\text{generators}&\text{order}\\ \hline
x,y&1920\\
h,h^x,h^y\quad(h=XYxy)&1920\\
xxx,yyy,xyxY,yxYx,xyXXY&128
\end{array}
$$
For the first row this gives a subgroup of $C$. The second is inside the derived group of the first, proving perfectness. The last gives $S$, a Sylow two-group even in $P$ since $|P|=2^7\cdot3^5\cdot5\cdot17\cdot19$. Comparing the products in both orders gives $Z(S)=\{1,a\}$. Finally start with $a$ and adjoin the conjugates of each new representative by $a,b,B$, identifying by the same pair. This yields $26163=|P|/1920$ conjugates, so the first row gives all of $C$.

## 3. The core and simplicity

Find the core of $S$ in $C$ by successively removing members for which either the $x$- or $y$-conjugate is absent, stopping on an unchanged pass. Every normal subgroup contained in $S$ survives. Conversely the final set is invariant under the two generators since it is finite and conjugation is injective. Thus it lies in all conjugates of $S$ and equals their intersection $E$. The output gives $|E|=32$, $C_C(E)=\langle a\rangle$ by the same two-product comparison, every square in $E$ belongs to $\langle a\rangle$, and exactly eleven elements of $E$ are involutions. Thus $E/\langle a\rangle$ is elementary abelian, $Z(E)=\langle a\rangle$ and $E'$ equals this center by noncommutativity. This gives the asserted extraspecial structure.

For completeness, $C/E$ is perfect of order $60$, so is $A_5$. To see this, any nontrivial simple quotient of a perfect group is nonabelian. A nonabelian simple group of order dividing $60$ must have order $60$. Indeed the proper possibilities divisible by five below $30$ have a normal Sylow five, and $30$ with neither a normal Sylow five nor a normal Sylow three would need $24+20$ nonidentity elements. At orders dividing $12$ use the action on at most four Sylow threes or the prime-power case. At order $60$ simplicity gives six Sylow fives and ten Sylow threes, since four Sylow threes would give a faithful action on four letters. There are five or fifteen Sylow twos. In the former case use the faithful action on five letters. In the latter case at most fifteen nonidentity elements remain outside the elements of order three and five. Hence two Sylow twos share an involution. Its centralizer contains both groups of order four and has order at least twelve by divisibility, giving a faithful action on at most five letters. In each case the image is $A_5$ by order and the sign.

The group $P$ is normally generated by $a$, since the image of $b$ after killing $a$ has order dividing both three and nineteen. Since $a$ is in the perfect $C$, also $P=P'$. A proper normal subgroup $R$ misses $a$. Its intersection with $E$ is trivial, since a nontrivial normal subgroup of the two-group $E$ meets its center. Hence $[R\cap C,E]=1$ and $R\cap C\le\langle a\rangle$ is trivial. Thus $a$ acts without nonidentity fixed points on $R$. The map $r\mapsto r^{-1}r^a$ is injective, hence surjective. This makes the action inversion and $R$ abelian. All conjugates act the same way, so the action of $P$ is abelian and therefore trivial. Thus $R=1$.

## 4. Replay

Run from this directory with Node 24.
~~~text
node cosets.mjs ../../Shared/catalogue_data/words.json 7 action
~~~
Compare with [janko3.txt](janko3.txt). The action check rejects a false relator, a pair using the same point twice, a false subgroup order, a subgroup exceeding its cap, and a malformed local word. The coset stage also runs its six negative checks. The largest sets of words held in the second part have at most $26163$ entries. No external group library or input image is needed.
