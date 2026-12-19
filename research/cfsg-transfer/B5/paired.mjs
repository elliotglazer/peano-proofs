// Finite checks for Paired, Crossings and EvenPairs, using only Node.
import assert from "node:assert/strict";
const range=n=>Array.from({length:n},(_,i)=>i);
const compose=(f,g)=>g.map(x=>f[x]);
const same=(a,b)=>a.length===b.length&&a.every((x,i)=>b[i]===x);
const fixed=(f,basis)=>basis.every(x=>f[x]===x);
const inverse=f=>f.map((_,i)=>f.indexOf(i));
function cyclicOrder(f){
  let m=1,t=f;
  while(t.some((x,i)=>x!==i)){assert(m<500); t=compose(t,f);m++;}
  return m;
}

// The odd-part conjugator in Crossings §4 need not invert the two
// involutions on the entire vector space. Check the fixed summand.
function linear(n){
  const V=range(2**n),maps=[];
  function extend(W){
    if(W.length===V.length){maps.push(W);return;}
    for(const a of V)if(!W.includes(a))extend(W.concat(W.map(x=>x^a)));
  }
  extend([0]);return maps;
}
for(const n of [1,2,3]){
  const q=2**n, vec=range(q*q),maps=linear(n);
  let cases=0, even=0;
  const A=range(q),K=A.map(x=>q*x);
  const v=x=>Math.floor(x/q);
  for(const f of maps)for(const g of maps){
    const a=vec.map(x=>x^f[v(x)]), b=vec.map(x=>x^(q*g[x%q]));
    const R=compose(a,b), order=cyclicOrder(R);
    let m=order; while(m%2===0)m/=2;
    if(m!==order)even++;
    let Q=vec;for(let i=0;i<m;i++)Q=compose(Q,R);
    const fixedA=A.filter(x=>x&&Q[x]===x);
    assert(fixedA.length>0);
    let t=vec;
    // These functions act on columns, so use the inverse of the right conjugator.
    for(let i=0;i<(m-1)/2;i++)t=compose(t,R);
    assert(fixedA.every(x=>K.includes(t[x])));
    cases++;
  }
  console.log("Odd-part transport, rank",n,"pairs",cases,"even product order",even);
}

// Full rank bilinear example. The equation L(phi(y),y)=phi(y) has
// solutions. Its consequence is that I + R_v never vanishes and two
// distinct additions from that coset cannot have a sum in it.
for(const [e,poly] of [[2,7],[3,11],[4,19],[5,37],[6,67]]){
  const q=2**e,V=range(q);
  const mul=(x,y)=>{
    let z=0;for(;y;y>>=1){
      if(y&1)z^=x;x<<=1;if(x&q)x^=poly;
    }return z;
  };
  const sq=V.map(x=>mul(x,x)), root=inverse(sq);
  assert(root.every(x=>x>=0));
  const R=V.map(y=>V.map(x=>root[mul(x,y)]));
  for(const y of V){
    assert.equal(R[y][y],y);
    if(y)assert.equal(new Set(R[y]).size,q);
    assert(!fixed(R[y],V));
    for(const x of V)for(const z of V)
      assert.equal(R[y^z][x],R[y][x]^R[z][x]);
  }
  const theta=R.map(r=>V.map(x=>x^r[x]));
  for(const s of theta)for(const t of theta)assert(!theta.some(h=>V.every(x=>h[x]===(s[x]^t[x]))));
  console.log("Bilinear identity and coset, rank",e,"ordered sums",q*q);
}

// Enumerate the odd projective linear matrices modulo scalars at prime q.
// A class of nonsquare determinant and order two has a cyclic odd torus.
// For every commuting projective involution in PSL, compare the two tori.
for(const q of [5,7,11,13,17,19]){
  const F=range(q), mod=n=>(n%q+q)%q;
  const squares=new Set(F.map(x=>mod(x*x)));
  const inv=F.map(n=>F.find(x=>mod(x*n)===1));
  const canon=v=>{
    const s=inv[v.find(x=>x!==0)];
    assert(s!==undefined);
    return v.map(x=>mod(x*s));
  };
  const det=([a,b,c,d])=>mod(a*d-b*c);
  const mul=([a,b,c,d],[e,f,g,h])=>canon([mod(a*e+b*g),mod(a*f+b*h),mod(c*e+d*g),mod(c*f+d*h)]);
  const projective=[];
  for(const a of [0,1])for(const b of (a?F:[0,1]))for(const c of (a||b?F:[0,1]))for(const d of F){
    const M=[a,b,c,d];if(det(M))projective.push(M);
  }
  const simple=projective.filter(M=>squares.has(det(M)));
  assert.equal(simple.length,q*(q*q-1)/2);
  const I=[1,0,0,1], invol=M=>!same(M,I)&&same(mul(M,M),I);
  const comm=(M,N)=>same(mul(M,N),mul(N,M));
  const inner=simple.filter(invol),outer=projective.filter(M=>!squares.has(det(M))&&invol(M));
  const tori=new Map();
  let pairs=0;
  for(const M of outer){
    const tor=simple.filter(x=>comm(x,M)&&!invol(x));
    assert.equal(tor.length,(q+(q%4===1?1:-1))/2);
    assert(tor.length>=3&&tor.length%2===1);
    const gen=tor.find(x=>{
      let m=x;
      for(let k=1;k<=tor.length;k++,m=mul(m,x))if(same(m,I))return k===tor.length;
      return false;
    });
    assert(gen);
    tori.set(String(M),{tor,gen});
  }
  // Each torus centralizer lies inside the torus. Test one representative
  // exhaustively in PSL, then test each possible competing torus below.
  const {tor,gen}=tori.values().next().value;
  assert.deepEqual(simple.filter(x=>comm(x,gen)),tor);
  for(const M of outer)for(const k of inner)if(comm(M,k)){
    const N=mul(M,k), A=tori.get(String(M)),B=tori.get(String(N));
    assert(B);
    assert(same(mul(mul(mul(k,A.gen),k),A.gen),I));
    assert(same(mul(mul(mul(M,B.gen),M),B.gen),I));
    assert(!comm(A.gen,B.gen));
    pairs++;
  }
  assert(pairs>0);
  console.log("PGL2("+q+")","outer involutions",outer.length,"incompatible torus pairs",pairs);
}

// Check the odd-order field-degree bound for cyclic rotation groups.
let tests=0;
for(const p of [3,5,7,11,13,17,19,23,29,31,37,41,43]){
  for(let f=1;f<=32;f++){
    const q=BigInt(p)**BigInt(f);
    const part2=n=>n&(-n);
    const rot=part2(q*(q*q-1n)/4n);
    const exp=part2(BigInt(f%2?2*f:f));
    assert(rot===2n||rot>exp);tests++;
  }
}
console.log("Outer exponent bounds",tests);

// A7: distinguish order-three classes and test all odd involutions in S7.
function perms(L){return L.length?L.flatMap(x=>perms(L.filter(y=>y!==x)).map(Y=>[x,...Y])):[[]];}
{
  const all=perms(range(7));
  const parity=g=>g.reduce((a,x,i)=>a+g.slice(i+1).filter(y=>x>y).length,0)%2;
  const alt=all.filter(g=>!parity(g)),comm=(x,y)=>same(compose(x,y),compose(y,x));
  const central=g=>alt.filter(h=>comm(g,h));
  assert.equal(central([1,2,0,3,4,5,6]).length,36);
  assert.equal(central([1,2,0,4,5,3,6]).length,9);
  const odd=all.filter(g=>parity(g)&&same(compose(g,g),range(7)));
  for(const x of odd){
    const invol=central(x).filter(y=>cyclicOrder(y)===2);
    assert(invol.some(y=>invol.some(z=>z!==y&&comm(y,z))));
  }
  console.log("A7 fixed fours for odd involutions",odd.length);
}
