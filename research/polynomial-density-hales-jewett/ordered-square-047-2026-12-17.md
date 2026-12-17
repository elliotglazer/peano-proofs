# A finite binary ordered-square bound at density 0.47

**Result.** For N >= 127, any subset of binary N by N arrays of density at least 47/100 contains two arrays with common exterior off B x B and constant opposite bits inside B x B, for some nonempty B. Diagonals and both orientations are included. This concerns the one-block binary square with no independent vector level. It is a finite bound with an arithmetic certificate, not a proof at all positive densities or a claim of priority. The target configuration is stated in the [Hexagon manuscript introduction](https://hexagonmath.org/pdf/2612.02600v1#page=2); the argument here does not assume that manuscript.

## 1. Symmetry mask and odd-cycle certificate

For each unordered off-diagonal pair mark it symmetric if its two bits agree, and otherwise record their orientation. Under uniform arrays the symmetry mask is G(N,1/2); conditional on that mask and the orientations, the symmetric bits and diagonal bits are independent fair bits. A legal B must be a clique in this mask. Choose a five-clique in the first N-1 positions deterministically from the mask, keeping the last diagonal bit as a spare. Condition on all remaining bits. The free fibers are the square-flip graph on 15 bits (the five diagonals and ten symmetric off-diagonals), Cartesian-producted with K2 on the spare diagonal. Its edges are all legal flips of the original problem; ignoring further edges gives an upper bound.

In G square K2, an independent set uses at most one lift per vertex and its projected vertices induce a bipartite graph in G, with the lift serving as the proper two-coloring. Each vertex-disjoint odd cycle in G forces deletion of at least one projected vertex. The exact replay below packs 1,972 disjoint 7-cycles in G on 32,768 vertices, so the conditional density is at most 30,796/65,536. One base cycle on a triple a,b,c starts at zero and flips the squares on ab, a, ac, b, c, bc, abc in that order. Every flip is between all-zero and all-one on its own square. Permuting the triple and fixing arbitrary bits outside its square supplies the candidate list. The greedy packing uses a fixed seed; optimality is irrelevant.

## 2. A five-clique with high probability

Split the first 126 sites into three disjoint pools of 42. In one pool let X count its 5-cliques. Pairing two 5-subsets by intersection size j gives

```
E[X^2] / E[X]^2
= (sum_{j=0}^5 binom(5,j) binom(37,5-j) 2^binom(j,2)) / binom(42,5)
= 987666 / 850668.
```

By Cauchy–Schwarz the chance of no 5-clique in a pool is at most 136998/987666. The three pools are independent. On failure the spare diagonal still pairs all words, giving density at most 1/2. The overall upper bound for a pair-free family is therefore

```
(30796 + 1972 (136998/987666)^3) / 65536 < 47/100.
```

All inequalities used for the numerical result reduce to integer arithmetic. Extra positions can be fixed by averaging, or ignored by the same sampling rule.

## 3. What scales and what does not

The symmetry-mask reduction works with arbitrary symmetric core size r. Choosing a clique by its mask does not bias the values on its cells. Conversely, the upper-triangle-plus-diagonal map sends uniform ordered words to uniform symmetric words and sends a legal ordered pair to a symmetric legal pair. This gives finite reductions in both directions for the *one-block binary square problem*, with elementary bounds on the mask search (even disjoint r-pools suffice). It does not dispose of the independent lower-level letters in full PDHJ.

A fixed gadget repeated on disjoint blocks gives at most a Cartesian power if only within-block moves are certified. For any proper q-coloring of that gadget, the sum of its colors modulo q properly colors every such power. Thus there is always an independent set of density at least 1/q in the within-block graph. Larger windows cannot reach arbitrarily small densities by repetition alone. The next structural target is a refinement genuinely using mixed positions between the blocks, or a family of certificates with increasing strength. No such refinement is claimed here.

## Exact replay (Node.js, no dependencies)

The search code generates a pack reproducibly, then the separate verifier checks that all vertices are distinct, every cycle edge is a legal comparable square flip, and the rational bound is strict.

```js
function pilot(r, trials) {
const at=Array.from({length:r},()=>Array(r));let m=0;
for(let i=0;i<r;i++)for(let j=i;j<r;j++)at[i][j]=at[j][i]=m++;
const V=1<<m;
const mask=B=>{let s=0;for(const i of B)for(const j of B)s|=1<<at[i][j];return s;};
const cycles=[];
for(let a=0;a<r;a++)for(let b=0;b<r;b++)for(let c=0;c<r;c++)if(a!==b&&a!==c&&b!==c){
let S=mask([a,b,c]);let steps=[mask([a,b]),mask([a]),mask([a,c]),mask([b]),mask([c]),mask([b,c])];
let base=[0];for(let t of steps){let p=base.at(-1);if((p&t)!==0&&(p&t)!==t)throw Error('invalid');base.push(p^t);}if(base.at(-1)!==S||new Set(base).size!==7)throw Error('not closed');
for(let out=(V-1)^S;;out=(out-1)&((V-1)^S)){
cycles.push(base.map(p=>p|out));if(out===0)break;
}
}
let best=[];let order=Array.from(cycles.keys()),s=42;
for(let rep=0;rep<trials;rep++){
for(let i=order.length-1;i>0;i--){s^=s<<13;s^=s>>>17;s^=s<<5;let j=(s>>>0)%(i+1);[order[i],order[j]]=[order[j],order[i]];}
const used=new Uint8Array(V), chosen=[];
for(const i of order){const vs=cycles[i];if(vs.some(v=>used[v]))continue;for(const v of vs)used[v]=1;chosen.push(vs);}
if(chosen.length>best.length)best=chosen;
}return {r,m,V,nCandidates:cycles.length,count:best.length,bound:(V-best.length)/(2*V),best};
}
const p=pilot(5,25);
if(p.count!==1972)throw Error("unexpected candidate packing");
const bit=(a,b)=>{let [i,j]=a<=b?[a,b]:[b,a];return i*5-i*(i-1)/2+j-i;};
const masks=new Set(Array.from({length:31},(_,k)=>{
  const B=k+1;let m=0;
  for(let i=0;i<5;i++)for(let j=i;j<5;j++)
    if((B&(1<<i))&&(B&(1<<j)))m|=1<<bit(i,j);
  return m;
}));
const seen=new Set();
for(const C of p.best){
  if(C.length!==7)throw Error("cycle length");
  for(let i=0;i<7;i++){
    const a=C[i], b=C[(i+1)%7];
    if(!Number.isInteger(a)||a<0||a>=32768||seen.has(a)||
       !masks.has(a^b)||(a&b)!==Math.min(a,b))
      throw Error("illegal flip or repeated vertex");
    seen.add(a);
  }
}
const choose=(n,k)=>{
  if(k<0||k>n)return 0n;
  let r=1n;for(let t=1;t<=k;t++)r=r*BigInt(n+1-t)/BigInt(t);
  return r;
};
let den=0n;
for(let j=0;j<=5;j++)den+=choose(5,j)*choose(37,5-j)*(1n<<BigInt(j*(j-1)/2));
const bad=den-choose(42,5);
if(den!==987666n||bad!==136998n)throw Error("second moment");
const c=BigInt(p.count);
if(100n*((32768n-c)*den**3n+c*bad**3n)>=47n*65536n*den**3n)
  throw Error("density comparison");
console.log(p.count,seen.size,"0.47 bound verified at N=127");
```
