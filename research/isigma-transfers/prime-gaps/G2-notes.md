# Notes on transferring the 34-shift sieve

These are original working notes for the argument in [G2.tex](G2.tex). PG denotes [the December paper, pg156-v1.0.0][pg]. The [initial study](FEASIBILITY.md) separates the three families of complete sums from the sieve.

## Logical target

A way to avoid any complexity issue about how many logarithms one has saved is to take the entire sequence of accuracy choices *outside* the proof. Start with a strict rational lower bound on an integral. Specify the tolerances in the diagonal, prime, and probe estimates at the outset. The character estimates can then use only fixed exponents. The number of Young steps to save e.g. $10^{-20}$ in an exponent may be enormous. It is still a fixed natural number. One must show that there is no need to run that procedure once for each point of a nonstandard box with a new loss chosen *at the point*. In the first implication of Young the unbounded dyadic height costs $2^{j(\lambda-2+\eta)}$. In the second the time costs $2^{j(\nu-8+\eta)}$. Both ratios are bounded away from one for $\eta\le 1/8$. Thus we can keep one loss per implication, even before truncating.

For $\mathcal K$ use the arithmetic table of PG §8.2. A refutation has a single finite certificate. Write $B(x)$ for a bounded search for the pair of consecutive primes inside $(x,2x+156)$. Then

$$
 \mathcal K\to\exists x_0\ \forall x\ge x_0\ B(x)
$$

is $\Sigma^0_2$. The [conservation appendix][cons] gives $\Pi^0_3$ conservation (dummy leading universal works). This yields the interval statement as well as arbitrarily large pairs. It would not do to apply just a $\Pi^0_2$ conservation theorem to the displayed implication. The proof of the latter statement alone can instead start with a given lower endpoint and choose a large enough interval.

## The small-character fork

Cyclotomic exclusion would give a particularly short version, see [the initial disk argument](FEASIBILITY.md). But there is a direct option. Fix $D$ first, use $\delta=1/(120D)$, then $\epsilon<\delta/200$. In the exceptional branch choose a *single* real zero $\beta$ of a *single* character of conductor $d_0$. All later estimates are uniform in the moving character of conductor $d$, except for a constant depending on $\beta,d_0$. No test deciding this alternative for infinitely many values of $D$ is needed.

The positivity argument for real characters cannot be replaced by evaluating the series at $1/2$. Under a supposed zero at one the product $\zeta L$ has a Taylor expansion about 2 on the whole disk of radius $7/4$. Its coefficients with the signs reversed dominate the finite positive Dirichlet polynomials expanded in $2-s$. At $s=1/2$ this bounds every finite sum over squares by a common number, contradicting the harmonic lower bound. The same positivity holds for the fourfold auxiliary series even at the primes dividing the conductors. For signs $u,v$ equal to $\pm1$, the four local signs $1,u,v,uv$ are either all $1$ or two of each. If one is zero, the remaining pair is $1,\pm1$, or consists just of the first factor. For $Y=C_{d_0}d^{32}$ the new vertical integral after shifting to $-1/4$ is $O_{d_0}(d^{-5}C_{d_0}^{-1/4})$, whereas the positive residue costs at most $O_{\beta,d_0}(d^{32\epsilon}\log(2d))L(1,\chi)$. This is enough for the chosen $\delta$.

For truncated Perron one need not prove the sharper minimum estimate in PG. With $X$ half-integral, move the contour for $(X/n)^z/z$ to $-\mathcal T$ or $+\mathcal T$ according as $n<X$ or $n>X$, keeping the top and bottom fixed at $\pm\mathcal T$. Integrating the exponential horizontally gives the error $(X/n)^c/(\mathcal T|\log(X/n)|)$, and the remote side satisfies the same bound. Near $X$ the harmonic sum over half-integers handles even $|n-X|<X/\mathcal T$. Take $c=1+1/\log X$. This avoids an oscillatory improper Fourier integral.

## Discontinuous tests

The occurrence of $p\le\log\log\log x$ is not an integer power comparison. One may take a rational approximation to the right side with error below one, or simply decide the finite list of open complements for the current $x$. The approximation route makes $W$ and $b_W$ available in one table. All clipping walls in the input exponents with rational coefficients reduce to integer power comparisons. The smooth Fourier decomposition needs genuine nonzero tests when picking the representative integer tuple in each retained box. Evaluate **every** potential tuple's test first, using the bounded simultaneous answer lemma. Once these bits are fixed, picking the first witness is bounded.

In a prime label the last exponent is $1-\sum_{i<j}u_i+O(1/\log x)$. There is a pitfall if the defining wall is the simplex itself. Use the cutoff of $\psi$ for the condition $x<N\le3x$ and extend labels across that simultaneous total near 1. The remaining active cuts concern proper subsets, a coordinate bin or a pair in a five-prime tuple. For a prime use the dedicated empty key. In a deletion term decide comparisons after both copies of retained coordinates have been identified. In a probe line term decide after substituting either $Q=D$ or $P=S$. A wall that vanishes identically there is not a null set.

## Simplifying the probe limit

At a site the unmarked product can be rewritten on $\Re w>0$ as

$$
 G_x(w)=\frac{\zeta_x(w)}{B_0}
 \exp\!\left(-\sum_{p>x^\rho}p^{-1-w/L}
                +O\left(\sum_{p\nmid W}p^{-2}\right)\right).
$$

On a fixed vertical box the large-prime sum tends to $\int_\rho^\infty e^{-wu}\,du/u$, by partial summation and geometric summation on the exponent intervals $[j,j+1]$. Hence the inverse diagonal correction is an exponential series in the measure $-{\bf1}_{u>\rho}du/u$. The tilted total variation is bounded by the exponential of $\int_\rho^\infty e^{-\Re w\,u}du/u$. For each fixed positive smoothing width, integrate term by term, first with all factors truncated. Two positive translations put the total beyond the support since $2\rho=.2965>.28661$. Only the terms of orders zero and one can remain. This dispenses with obtaining an entire family of fragment laws with unbounded numbers of components. It also works on the signed reflected line.

For the total-frequency tail fix $s=\Gamma_1+\Gamma_2$. After absorbing logarithms the kernel is bounded by $D_\infty(s)^{-14}D_\infty(\Gamma_1)^{-3/4}D_\infty(\Gamma_2)^{-3/4}$ inside $|s|\le L$. Cauchy gives an explicit $O(R^{-1/4})$ tail when one $|\Gamma_j|>R$. Outside this strip the cost is $L^{-14}\log^C(2/\epsilon)$, with $\epsilon=L^{-C_0}$. Therefore one can really choose total-frequency boxes *before* a mesh for the site and mark variables.

## Fixed arithmetic

In units of $10^{-18}$ the positive term is at least $955507995706169844$ and the costs are at most $954976963730268195,19679649802718,302887000899400,135521313791279$. Their difference is $72944011408252$. Removing the $10^{-5}$ mesh allowance leaves $62944011408252$, larger by $12944011408252$ than $10^{18}/20000$. The mesh index $2^{30}$ specifies $2^{2^{30}}$ panels per axis. No expanded mesh is needed. The reduction depends on PG's previous analytical enclosures and numerical evidence, which are separately identified in [the record](G2-record.md).

[pg]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/pg156-v1.0.0/prime-gaps-156-pa.tex
[cons]: https://github.com/elliotglazer/peano-proofs/blob/6edd00c8bd8b5f804e899241593ad09293353378/releases/v1.28.0/erh-isigma1.tex#L16190-L16388

## Integer substitutions for the distribution estimates

Use $T$ for the integer level in millionths, $a$ for its integer threshold and $t=T+2$. In the ternary calculation use $d=2T-10^6+10$, $m=2\cdot10^6\mu$ and $r=\max(0,\min(3d,m-d))$. Thus $r=3\cdot10^6s$ at the upper corner. The triplet below consists of $24\cdot10^6$ times the two positive margins and $10^6$ times the lower-divisor margin before halving. For the direct test use

$$
 (24(10^6-d)-36t-12m,\quad24(10^6-3d-t-m),\quad
           d-2-(2t-10^6)).
$$

For the averaged test add $r$ to the first coordinate and replace the second by $12(10^6-t)-6m-18d$. These factors are integral even at the transition cut. The following JavaScript reproduces the arithmetic substitutions in G2. It only needs integer operations, floor and ceiling. In these loops all products fit below $2^{53}$, each non-integral quotient in a floor or ceiling is separated from an integer by at least $1/3477$, and every integral quotient is exactly representable. The return objects for the exponent table also identify all minimizing rows.

```javascript
function rows(){let R=[['P',525858,399999]];for(let i=1;i<=81;i++){let T=Math.ceil((6379+i)*286600/3477);R.push(['S'+i,T,4*T-1700000-Math.min(3474,Math.floor((8599275-16*T)/47))])};[532888,534040,535192,537470,541220].forEach((T,i)=>R.push(['C'+(i+1),T,[430000,435000,440000,450000,465000][i]]));return R;}
function exps(R){let M={};for(let [row,T,a] of R){function set(k,x){if(!M[k]||M[k][0]>x)M[k]=[x,row];else if(M[k][0]===x)M[k].push(row)}
let C=row.startsWith('C'),a0=a-(C?2:0),A=4*T-1700000-a0,e=5*A+68,z0=T+2-525000,y0=a0-400000,h0=2*T-1000000;
set('D',a+2000000-4*(T+2)-17);set('E',4*T-2000000-1)
if(['C4','C5'].includes(row)){set('negative d0',-(4*(T+2)-1700000-a));continue}
let yp=y0+Math.ceil((e+1)/5),xp=Math.ceil(2*(e+1)/5),gp=Math.ceil(2*(e+1)/3),qm=400000+8*(z0-2)-2*yp-xp-gp,L1=99988-Math.ceil(2*e/5), L2=99988-Math.ceil(7*e/5),Um=99998-Math.ceil(gp/10),jm=T-400000-yp,jp=T-a0+4,up=Math.min(3*83299,Math.max(179800,3*(179800-(2*h0-1))));
set('1',100000-2*(A+8)-12);set('2',qm-(200000+8*z0+12));set('3',Math.min(5*(99999-L1)-2*e,5*(99999-L2)-7*e));set('4',Um-4*e);set('5',qm-L1-L2-8*e);set('6',L1+L2-4-8*z0-2*y0-12-8*e);
if(C)set('8',Math.min(L1-h0-9,h0+jm-4-L1,L2-(jp+h0+11-L1),2*jm+h0-L1-4-L2));else set('7 times 3',Math.min(3*(L1-3)-up,3*(jm-3-L1),3*(L2-h0-9),3*(jm+h0-4-L2)-up));}return M;}
function tri(R,boost=0){let M={};for(let [row,T,a] of R){let C=row.startsWith('C'),i=Number(row.slice(1)),k=(C?(i<=3?'C1-C3':'C4-C5'):row==='P'?'P':i<=73?'S1-S73':'S74-S81'),type=['C1-C3','S74-S81'].includes(k)?2:1,t=T+2,d=2*T-1000000+10+boost,m2=C?[280000,270000,270000,200000,140000][i-1]:3*a-1000000,s3=Math.max(0,Math.min(3*d,m2-d)),first=24*(1000000-d)-36*t-12*m2+(type===2?s3:0),second=type===1?24*(1000000-3*d-t-m2):12*(1000000-t)-6*m2-18*d;M[k]=[Math.min(M[k]?.[0]??Infinity,first),Math.min(M[k]?.[1]??Infinity,second),Math.min(M[k]?.[2]??Infinity,d-2-(2*t-1000000))]}return M}
const R = rows()
const M = exps(R)
const N = tri(R)
const margins = Object.values(N).map(v => v[2])
const shifted = Object.values(tri(R,-4)).map(v => v[2])
const check = [M,N,margins,shifted]
check
```

The minima on lines 1 through 6 of PG B.5 are $93024,114227,59,29083,73280,1$, and those on 7 and 8 are $17898/3,17185$. Rows S18 and S79 give the last unit on line 6. The reserve capacities have minima $296501,103431$. On C4 and C5, $-d_0\ge112$. The five ternary triples are
$(1427652,2855160,4)$,
$(13284,26424,4)$,
$(49884,2732550,4)$,
$(3166,2690580,4)$ and
$(452208,904272,4)$.
As a negative test, lowering the target $d$ by four units changes all five last margins to zero and hence violates the strict inequality. This is a useful check because an off-by-one at either end of the width-two divisor interval would give a different last margin.

## Sign decisions in the Fourier argument

The inequality for a sum of absolute values uses one conjugate phase per modulus. At each fixed point of the continuous integration domain, these can all be decided with two open tests per discrepancy. There is no need for a code of the phase as a function of the point. Integrate the bound on the absolute value of the continuous discrepancy instead. A similar issue in Young's shift concerns the colliding zeta poles at $\tau=0$. Their combined principal part is a divided difference, with the continuous extension given by a line integral of the derivative. Imposing a hard test for equality of real times would be a poor representation here.

## Independent polynomial calculation for the two marks

To check the identity used in G2:probe independently of how PG implemented it, take the doubled rates in the order $w_1,w_2,\eta_1,\eta_2$. Write $Z$ for $Q=D$ and $H$ for $P=S$. Each row specifies the order, the zero-based index of the gap variable and the coefficient with its sign. The empty row $DSQP$ has no contribution. All tail forms have coefficients in $\{0,1,2\}$. They are nonzero, so one gcd test suffices. Encode the four exponents in radix 16, since their sum after clearing denominators is eleven. Here is the full arithmetic, using ECMAScript 2020. The result records the number of terms before adding the target, the degree of the clearing product, the support size of the expanded target and the number of nonzero differences.

```js
function testKernel(removeSign = false) {
  const unit = i => [0,1,2,3].map(j=>+(i===j))
  const plus = (x,y) => x.map((a,i)=>a+y[i])
  const zero = [0,0,0,0], all = [1,1,1,1]
  const X = plus(unit(0),unit(1)), U = plus(unit(2),unit(3))
  const sectors = [
    ["QPDS",3,8],["QDPS",2,5],["QDPS",3,8],
    ["QDSP",2,4],["DQPS",2,4],["DQPS",3,8],["DQSP",2,3],
    ["ZPS",1,1],["ZSP",1,1],
    ["QDH",2,-1],["DQH",2,removeSign?1:-1]
  ]
  const terms=[], G={}
  function append(num,den,forms,extra=[]) {
    const F={}
    for(let f of forms) {
      const g=f.every(k=>k%2===0)?2:1
      const key=f.map(k=>k/g).join("")
      den*=g
      F[key]=(F[key]||0)+1
      G[key]=Math.max(G[key]||0,F[key])
    }
    if (num%den!==0) throw Error("scale")
    terms.push([BigInt(num/den),F,extra])
  }
  for (let i of [0,1]) for(let j of [2,3]) {
    const Q=unit(i).map((a,k)=>2*a-X[k])
    const D=unit(j).map((a,k)=>2*a-U[k])
    const rates={P:X,Q,S:U,D,Z:plus(Q,D),H:all}
    for (const [name,r,w] of sectors) {
      const L=[...name].map((_,k)=>[...name.slice(k)].map(c=>rates[c]).reduce(plus,zero))
      append(4*w,2,L.concat(Array(5-L.length).fill(L[r])))
    }
  }
  const target=[unit(2),unit(3),all]
  for(let i=0;i<4;i++) for(let j=i+1;j<4;j++) target.push(plus(unit(i),unit(j)))
  append(4,1,target,[0,1,2,3].map(i=>all.map((_,k)=>+(k!==i))))
  function expand([a,F,extra]) {
    let P=new Map([[0,a]])
    const factors=[...extra]
    for(const k in G) for(let j=F[k]||0;j<G[k];j++) factors.push([...k].map(Number))
    if(factors.length!==11) throw Error("degree")
    for(const f of factors) {
      const Q=new Map()
      for(const [m,b] of P) for(let i=0;i<4;i++) if(f[i]) {
        const t=m+16**i
        Q.set(t,(Q.get(t)||0n)+b*BigInt(f[i]))
      }
      P=Q
    }
    return P
  }
  const right=expand(terms.pop()),diff=new Map(right)
  for(const term of terms) for(const [m,b] of expand(term)) diff.set(m,(diff.get(m)||0n)-b)
  return [terms.length,Object.values(G).reduce((a,b)=>a+b),right.size,
          [...diff.values()].filter(v=>v!==0n).length]
}
;[testKernel(),testKernel(true)]
```

The result is `[[44,16,330,0],[44,16,330,162]]`. The second calculation reverses the sign on the reflected negative line in the order where $D<Q$. The resulting 162 errors are a check that the signed line terms survive the manipulation.
