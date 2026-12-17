# Smith–Toda #308: a relative simplicial section of a positive attaching layer

December 14, 2026. Supplemental audit for [#308](../releases/v1.0.0/308.tex) and the [earlier comparison notes](308-followup-2026-12-14.md#even-spectrum-strict-mu-dec11). This is a local finite formula, not a proof of the release, a prime cutoff, or the ACA₀/TREE claim.

## A relative orbit comparison, not just a cofiber calculation

Let $G$ be finite, let $L\subseteq W$ be an invariant inclusion of based simplicial sets, and suppose $W=\bigvee_{d\in D}W_d$ for a finite free left $G$-set $D$. The $G$-action sends $W_d$ to $W_{gd}$; all simplicial structure maps stay in a summand or go to the basepoint. Give $EG_q=G^{q+1}$ its usual deletion/repetition operators and diagonal action. The equivariant label $a:D\to G$ takes a chosen representative of each orbit to 1. Let $F(X)=EG_+\wedge_G X$.

**Claim.** For any based simplicial map $f:L/G\to Z$, the projection
$$
F(W)\mathbin{\cup}_{F(L)} Z\;\longrightarrow\;(W/G)\mathbin{\cup}_{L/G} Z
$$
is a simplicial homotopy equivalence **relative to $Z$**. On the left, $F(L)\to Z$ factors through $f$ and the orbit projection. Neither injectivity nor a normal form for $f$ is needed for the homotopy.

Write a nonbasepoint $w\in W_q$ in its summand $d$. On orbit classes the section is $[w]\mapsto[(a(d),\ldots,a(d)),w]$. It is well-defined by equivariance. It commutes with faces and degeneracies, including when a face collapses to the smash basepoint. The section preserves $L$. On a Borel simplex $[(g_0,\ldots,g_q),w]$ and $\beta:[q]\to[1]$, replace coordinate $g_j$ by $a(d)$ exactly when $\beta(j)=1$. This gives a simplicial prism from the identity to section-after-projection. Pulling back along an ordinal map commutes literally with the mask, including surjections with repeats. The projection forgets the group coordinates at every stage, and the prism preserves $F(L)$. Therefore the prism descends through the left pushout as the identity on $Z$ throughout; both inverse maps descend as well. This is a relative boundary comparison before passing to stable homotopy, not a computation of only the cofiber. Computing the mask does not require testing equality of any two elements of $Z$.

## Exact applicability to the positive free attaching layer

Take a semirepresentable generator $i:G_m(U)\to G_m(V)$ with $m>0$. In the finite-enriched Day coend for $Y\wedge G_m(V)^{\wedge r}$ at spectral level $n$, summands are indexed by **ordered** disjoint $m$-subsets $D=(B_1,\ldots,B_r)$ of $[n]$. The complement indexes the old coefficient $Y$ and the fibre uses $r$ relabelled copies of $V$. Internal coordinate permutations of one block do not identify different block tuples. In the punctured cube each summand is the subspace with some factor in $U$. Simplicial degree maps do not change the block tuple unless they send the entry to the basepoint. Thus the relative comparison applies to both the total space and the full punctured boundary, not only the all-new cofiber.

The arity group $\Sigma_r$ acts freely on the tuple because all blocks are nonempty and distinct. Compute $a(D)$ by sorting the blocks by their minima and taking the unique permutation that carries the sorted tuple to $D$. For a subgroup $H\leq\Sigma_r$, instead use the lexicographically least tuple in the finite $H$-orbit and find the unique element carrying it to $D$. Neither recipe compares coefficient labels. A twist that acts also inside every block does not change this computation. There are no tuples for $n<mr$. There is no division by $r!$ or $|H|$; in particular $r=p$ is included.

For the usual punctured-cube presentation of the $r$-th piece of a commutative attaching filtration, apply the proof levelwise to its **actual** boundary map. The projection is natural in spectrum coordinates, hence a levelwise weak equivalence on the pushout. The sections need not commute with the additional symmetric group on spectral coordinates, and are not claimed to be maps of symmetric spectra. With a finite list of compatible label choices $a_0,\ldots,a_k$, the formula for $\beta:[q]\to[k]$ using label $a_{\beta(j)}(d)$ gives the simplex of comparisons between the resulting sections, compatible with deleting or repeating a parameter vertex. The same works for choices pulled back along a given sector-preserving string on entries whose final image is nonzero. This does not give multiplicative coherence for arbitrary maps that do not preserve the sectors.

## Prerequisites and limits

The cell conventions agree with [Pereira, §4.2, proof of Theorem 1.2](https://arxiv.org/pdf/1410.4816) and the classical comparison in [Hausmann, Proposition 3.6](https://msp.org/agt/2019/19-3/agt-v19-n3-p12-p.pdf#page=21). The proof gives an ordinary levelwise relative section on specified free supports, not genuine equivariant cofibrancy. The comparison starts with the given coend and attaching labels. Positive $J_p$ acyclicity still needs the derived-smash/local equivalence check for the actual generating acyclic cylinders and the finite-support propagation to general flat relative models. Full signed power comparison and attaching-map existence remain separate. At $m=0$ the blocks can be empty and the claim can fail: a nontrivial $G$ acting trivially on the nonbasepoint of $S^0$ gives a projection that forgets $BG$.

### Finite controls (not formal verification)

The code exercises 3339 ordered supports, 40559 equivariance checks, 5824 face/degeneracy identities, 1080 boundary glue checks, and 5648 arbitrary ordinal-map checks.

```js
console.log((() => {
const pick=(xs,k)=>k===0?[[]]:xs.flatMap((a,i)=>pick(xs.slice(i+1),k-1).map(b=>[a,...b]));
const perm=(xs)=>xs.length===0?[[]]:xs.flatMap((a,i)=>perm(xs.filter((_,j)=>i!==j)).map(b=>[a,...b]));
const ids=n=>Array.from({length:n},(_,i)=>i);
const act=(g,D)=>{const O=[];for(let i=0;i<D.length;i++)O[g[i]]=D[i];return O;};
const tau=D=>ids(D.length).sort((i,j)=>D[i][0]-D[j][0]);
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const cmp=(a,b)=>{if(!eq(a,b))throw new Error(JSON.stringify({a,b}));};
const decomp=(S,m,r)=>!r?[[]]:pick(S,m).flatMap(B=>decomp(S.filter(x=>!B.includes(x)),m,r-1).map(D=>[B,...D]));
let supports=0,actions=0,faces=0,schemes=0,glues=0,surjections=0;
for(let n=1;n<=7;n++)for(let r=1;r<=4;r++)for(let m=1;m*r<=n;m++){
  const gs=perm(ids(r));
  for(const D of decomp(ids(n),m,r)){
    supports++;
    const a=tau(D);cmp(act(a,a.map(i=>D[i])),D);
    for(const g of gs){cmp(tau(act(g,D)),a.map(i=>g[i]));actions++;}
  }
}
const H=(word,mask,t)=>(word===null?null:word.map((g,j)=>mask[j]?t:g));
for(let r=1;r<=4;r++){
 const gs=perm(ids(r)),t=gs.at(-1);
 for(let q=0;q<=11;q++){
  const word=ids(q+1).map(i=>gs[(i*i+3*i+q)%gs.length]);
  for(let pivot=0;pivot<=q+1;pivot++){
   const mask=ids(q+1).map(i=>+(i>=pivot));
   const w=H(word,mask,t);schemes++;
   if(!pivot)cmp(w,word.map(()=>t));
   if(pivot===q+1)cmp(w,word);
   for(let j=0;j<=q;j++){
    const del=z=>z.filter((_,i)=>i!==j),rep=z=>z.flatMap((v,i)=>i===j?[v,v]:[v]);
    cmp(del(w),H(del(word),del(mask),t));
    cmp(rep(w),H(rep(word),rep(mask),t));
    faces+=2;
   }
   // Glue any point of the lower stage to the arbitrary old target.
   for(const glue of [null,'old-7','old-4']){
    const toOld=(v,x)=>x.low?glue:{v,payload:x.payload};
    cmp(toOld(H(word,mask,t),{low:true}),toOld(word,{low:true}));
    glues++;
   }
  }
 }
}
// Pullback masks/words along every increasing (not necessarily strictly) map.
function mono(a,b,min=0){return a===0?[[]]:ids(b).slice(min).flatMap(i=>mono(a-1,b,i).map(t=>[i,...t]));}
for(let a=1;a<=5;a++)for(let b=1;b<=6;b++)for(let p=0;p<=b;p++){
 const w=ids(b).map(j=>j%3),m=ids(b).map(j=>+(j>=p));
 for(const f of mono(a,b)){const get=x=>f.map(i=>x[i]);cmp(get(H(w,m,5)),H(get(w),get(m),5));surjections++;}
}
return {supports,actions,schemes,faces,glues,ordinalMaps:surjections};
})(););
```
