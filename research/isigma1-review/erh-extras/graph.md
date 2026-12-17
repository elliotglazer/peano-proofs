# ER-X1. A six-site graph test for I-05

Independent diagnostic, 17 December 2026 UTC. The [program](graph_instance.py) and [run](graph-instance.log) test a finite instance of §11, especially 7326–7382, 7438–7535 and 7696–7719 of [R](../../isigma1/erh-isigma1.tex#L7326-L7535), SHA-256 `f8f6927801819ec9de5a0f25fda1e1634d3356d689fcdc74740567a151627167`. I compared the placement rule in [the PA draft](../../erh/erh.tex#L18545-L18666), SHA-256 `1adbee0ade9391ff1dcec426e2300db77e37751b11ff02fc1f772c794adcd6cd`. The earlier [diagnostics](../../isigma1/checks/dicross-check.py), SHA-256 `4d244165427a1cab4a153921dec7888d844fe561fa440f382195dbaa3c318072`, test shared rails, routing intervals, packed radix and signed digits. This new exercise covers the six-site choices, collisions and integer resource calculation independently.

The finite test passed. Reproduction used `python3 -B graph_instance.py` with CPython 3.12.14, assertions enabled, and the standard library only. The file and log hashes are `400fbe60ec7b2bff976ee3a4ac76032bac6cb6de6106e554d52dd2e483e17aef` and `0d7862a122be9b1cbf63d4dc9f545b514e166073286d6dd81cd84137aac47906` respectively. Neither the proof nor its earlier review is edited.

## What was tested

Two distinct risks were loss of multiplicity inside a fixed histogram and inconsistent placement of a shared old endpoint. To test them together I constructed a small explicit routing on the six sites, then applied its exact width accounting to a complete tagged graph. I restricted the input widths to two regimes where elementary routes suffice. This avoids assuming a general-purpose simulation procedure in the example. I did not implement the full asymptotic simulation, the graph recursion or the final rank contradiction.

On the six sites take two demanded wires $AB,CD$. Use the following routes, with fractions for the bulk data before rounding.

| Wire | Route fractions |
| --- | --- |
| $AB$ | $ACB$ takes $8/18$, $AMCB$ and $ACNB$ take $5/18$ each |
| $CD$ | $CMD,CAMD,CND,CBND$ take $5/12,1/12,5/12,1/12$ respectively |

Along each route equality at the intermediate vertices gives one extension of consistent endpoint bits. Thus these bulk data can be checked by lengths. A small skew along the two noncentral $AB$ routes and between the sides of the $CD$ routes gives both possible energy preferences. The exact counts use the integer quotients in `widths`. The width vector includes both the routed bits and all charged selector copies. In the mass order
\[
 AC,AM,CM,DN,\quad BC,BN,CN,DM
\]
the relative masses are $(24,12,40,48,24,12,40,48)/93$. For example the balanced $CD$ route has widths $1/12,1/12,5/12,1/2$ on each side per unit demand, giving squared cost $31/16$ in this norm. The unskewed $AB$ route gives $2[(13/18)^2(93/24)+(5/18)^2(93/12+93/40)]$ against demand cost $3$. Such a computation would not prove the desired uniform bound on combined data because of the cross terms.

## Ordered selectors and integer contractions

I reserved the first three bit-pairs for an actual signed table. For a single bit-pair, with terminal pins $a,b,c,d$, the four summands enforce $a=b,c=d$ and have additional factors
\[
                         1-a,\qquad a,\qquad c,\qquad -c .
\]
The first two constraints are imposed at $A$ and the other two at $C$. Each of the four terms uses its indicated pair of routes, with equal routes allowed for distinct indices. Each selector digit occupies two bits on each of the five edges $AC,BC,CM,DM,DN$. They form a spanning tree. The tables at **each vertex separately** use only local legs and enforce agreement of their selector copies. Unused data pins in the test are fixed to zero. The common digit indicates which such pins may be omitted when computing the actual routed lengths. A root index is exposed to keep track of each summand before summation.

The calculation builds integer tables and performs exact integer joins followed by summation over all shared fields. The first layout combines $ACM$, $DN$, $B$ and the second combines $BCN$, $DM$, $A$ before the final contraction. I compared every coefficient, retaining the selector, with the demanded wire coefficient times its specified factor. This tests both possible first orders of contraction. For three pairs there are $4^3=64$ ordered words in 20 histograms. Each histogram contains exactly $3!/\prod_i h_i!$ words. Each word has the same total lengths as the others in that histogram, since the lengths are sums of per-term costs. The entries themselves need not agree. I kept all 64 words in checking the sum against the desired two independent three-bit wires on every one of $16^3=4096$ boundary rows. Thus 81,920 histogram sums were tested. The computation picked a single layout per histogram for this small calculation, having first checked that either layout works on every one-bit entry at every selector.

| Altered rule | Failure detected |
| --- | --- |
| Omit the selector broadcast on $BC$ | 8 of the 64 one-pair entries with selector retained |
| Use just the canonical order with the multinomial coefficient | 48 of 4,096 boundary rows |
| Drop all negative signs | 56 of 4,096 boundary rows |

The second change fails even though the number of words is correct. For example a row assigning $a$-bits $0,1,0$ and $c$-bits all zero has only one possible nonzero selector word. With its histogram fixed, moving either digit to another position changes this entry. The ordered selector in R 7364–7380 resolves that issue.

## Translated graph

Use a directed triangle with one base arc in each direction between every distinct pair. Each base has two incoming and two outgoing slots. The lane digits are five color bits, one slot bit, a six-bit tag and one remaining bit. The six translations are given explicitly by `translations`, acting by XOR and changing all kinds of digits across the graph. The greedy admissible tag shifts are $(1,16,4)$. There are 24,576 old positions, 49,152 directed arcs, $K_d=64$, $q=48$, and 384 new positions. The arc widths are integers. In each bundle the heavy wire has width close to $114688$ per occurrence, and the light wire close to 64. The choice alternates by bundle. Widths vary even on congruent kinds of arc.

I classified every ordered arc by the two endpoint bits, recording the assigned outgoing slot digit separately. Each pattern at a base arc, source tag and remaining index occurs eight times for each fixed slot digit. Each bundle concatenates 16 thick–thick fields, and gets 32 thin-source and 16 new opposite-source demands. I intersected the 48 successive integer parts of each concatenation with its original field intervals. The original fields have total width 4,230,217,776 bits. The program uses the interval lengths rather than storing all assignments to these bits. In 10,634 cases a part straddled old field boundaries. All parts were contiguous and exhaustive with the same endpoint order on both ends. Every old arc retained exactly its original total bit count over this split. The graph has 36,864 paired occurrences.

In both layouts every old position had one image across **all incidences**. Every new position had exactly 96 appearances in each of the roles $A,B,D^*$. The last count consisted of 64 mixed and 32 thin–thin occurrences. Every pair of remaining-lane translates had corresponding carriers, with identical slot types and the same lane displacement. This uses slot structure, independently of the lengths or the ordered words on the slots.

| Altered rule | Failure detected |
| --- | --- |
| Use zero tag shifts, reassigning the bundles accordingly | 18,432 occurrences of $D^*=A$ or $D^*=B$ over both layouts |
| Choose the cheaper retained layout independently at every paired occurrence | 6,160 old positions with inconsistent images |

The two altered rules directly test the separation in R 7493–7503 and the shared choice in R 7516–7518. Both safeguards are present.

## Energy and integer slots

Let $p_0=1/(nd)$ and $p'=1/(n'd')$. For a paired occurrence of widths $a,b$ the input cost times $p_0$ is $3a^2+b^2$. The first splitting raised the total relative cost by at most $3/4$ per paired occurrence by even rounding. The maximum relative supply cost divided by this paired cost was
\[
                          \frac{408582342701}{210464610496}<\frac{49}{25}.
\]
This maximum is uniform over all local histograms. A width vector for a word is the weighted mean of the four vectors with all three selector digits equal, with weights $h_i/3$. The squared norm is convex, so checking all four extreme words suffices. The first run over a single deterministic word assignment had already attained this maximum. For a direct check, take the maximum of `Fraction(energy480(costs),before)` over the iterations immediately after the assignment of `before` in the loop over paired occurrences. I reran this variant and obtained the identical fraction.

For that assignment the two retained costs multiplied by $480p_0$ were $439396125463532250$ and $439427520089682732$. I retained the first globally. With $d'=65536$, $p_0/p'=512$, the surviving slot numbers are $(132,66,220,264)$ per role type. Thus each vertex uses $96(132+66+220+264)=65472$ slots per direction, leaving 64 zero slots per direction. The program adds the latter in a tag cycle and checks all degrees. Splitting each field as evenly as possible leaves the ratio of new to old squared energy
\[
 \frac{45038245634144993280}{47666117595654782976}
                    =\frac{894829544110}{947040669037}<0.945.
\]
To check what happens for **every** word assignment, let $U$ be the sum of $3a^2+b^2$ over the paired occurrences, $r=408582342701/210464610496$ and $S_j=\lfloor 512q_j\rfloor$ for each of the four masses $q_j$. Take $\beta=\max_j512q_j/S_j$ and let $Y$ be the old width norm. One common layout always retains at most $rU/(2p_0)$. The new energy divided by $Y^2$ is at most
\[
 \frac{\beta r U/(2p_0)+36864\big(\sum_j S_j\big)/(4p')}{Y^2}
 =\frac{304325734785125791797699}{313214857265739710933696}
 <0.972<\frac{49/25}{2(1-1/64)} .
\]
Here the second summand uses the $S_j/4$ integer rounding loss at every field. All numerical comparisons are by integer products or exact fractions.

Thus this example exercises the loss from **both** integer subdivisions and the selector overhead, as well as the role and multiplicity conditions. The restrictions on the example matter. The chosen paths are witnesses only for these particular widths. The local contracted test is independent of the large graph computation, which verifies the routing lengths and incidences symbolically. This supports the specific reviewed steps under stress without asserting a new uniform estimate.

