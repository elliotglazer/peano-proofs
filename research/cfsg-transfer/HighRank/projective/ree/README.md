# Recognition after removal of the field quotient

The [assembled dependency check](Dependencies.md) gives a direct replacement for the order citation at five, checks the output against the coefficient data and supplies [a second integer replay](independent.py) of the exponent tests without NumPy.

**Endpoint.** Use [the hypotheses in §2 of 01](../01-eight.md) with \(g=1,\ q>5\). The preceding projective reductions, in particular [08](../08-characteristic.md), [10](../10-hall.md) and [11](../11-order.md), give the order \(q^3(q-1)(q^3+1)\), \(q=3^f\), \(f\ge3\) odd, and the needed character and torus data. Under those inputs the simple group has the exact half-\(G_2\) output at tag \(2\) and index \((14,0,3,f)\). This last assertion follows by applying uniqueness to the model proved to have these same inputs in R7.

| Result | Input and conclusion |
| --- | --- |
| [R1](01-action.md) | A product count at a split torus element gives the exact centralizer of each nonzero translation. Its normalizer construction gives the doubly transitive point action and the Sylow three-subgroup \(U\). |
| [R2](02-centralizer.md) | The orbit quadruples from [05](../05-moving.md) exhaust the missing involution entries, then cancel in a product count with two odd inputs. This gives \(U'=\Phi(U)=M\) of order \(q^2\), \([U,M]=Z(U)\) of order \(q\), and the centralizers outside \(M\). |
| [R3](03-law.md) | The cyclic torus determines the multiplication on \(U\) up to a single Frobenius power \(\sigma=3^j\). This uses the class-three commutator identity and coprime splitting on elementary abelian groups. |
| [R4](04-thompson.md) | From the normalizer of a Sylow two-subgroup and an inverter at seven one obtains a nine-letter calculation and the necessary field identity (T). |
| [R5](05-exponent.md) | Two quadratics and a shift of four give bounded polynomial relations. The supplied witnesses verify the nonvanishing and the finite exclusions. Thus \(j=(f+1)/2\). |
| [R6](06-uniqueness.md) | Two actions at the same parameter have identical inversion on \(M\) by a difference calculation, with a separate cubic test for \(q=27\). Involution fixed point sets then determine the whole permutation. |
| [R7](07-model.md) | The prescribed seven-dimensional matrix group is simple with involution centralizer \(\langle t\rangle\times\mathrm{PSL}_2(q)\). Apply the same projective argument to this group before comparing actions in R6. The final isomorphism supplies the requested finite list. |

The exponent check is independent of the group tables. Run the following in this directory with Python 3.10 or later and NumPy.

~~~text
python -B -X utf8 exponent.py
~~~

The captured [output](exponent.txt) covers 181 specializations and 1,153 necessary counterexample candidates, the largest of field degree 337. See R5 §§5–7 for the test logic, bounds and negative controls. The SHA-256 inputs to this run were

~~~text
3265c08f61a242d3cffe32e29962ed035fb1b74c5b9b2cc12b882316ce03d039  exponent.py
552fb0aecd07d4f694f78319fba94b59a66ee218313115aa5cd62885f3bf3b38  witnesses.json
~~~

The comparison throughout R1–R6 is [Michel Enguehard, *Caractérisation des groupes de Ree*, Astérisque 142–143 (1986), 49–139](https://www.numdam.org/item/AST_1986__142-143__49_0/), especially §§4, 6–8. The linked papers give the arguments used here directly, including the fixed tests in place of any external exceptional parameter list. R1–R3 do not assume R4–R7 or removal of a nontrivial field quotient. Thus their use on smaller trivial-field inputs in field descent is independent of recognition.
