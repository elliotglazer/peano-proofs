// Independent finite-model checks for Interchanges §§5–6, Directions and PairConclusion.
// Run with node. None of the models is assumed to be an ambient simple group.
import assert from "node:assert/strict";

const range=n=>Array.from({length:n},(_,i)=>i);

// Enumerate every binary matrix up through rank of the ambient space four.
// Require the graph of A^t to be carried to the graph of B^t by u, as sets.
let all=0,cubic=0,accepted=0,excluded=0;
for (let n=1;n<=4;n++) {
  const size=1<<n, V=range(size);
  for (let mask=0;mask<(1<<(n*n));mask++) {
    all++;
    const D=V.map(x=>{
      let y=0;
      for(let j=0;j<n;j++) if((x>>j)&1) y^=(mask>>(n*j))&(size-1);
      return y;
    });
    if(!V.every(x=>D[D[D[x]]]===0)) continue;
    cubic++;
    const t=([x,y])=>[x,y^x^D[y]];
    const u=([x,y])=>[x^D[D[x]]^D[y],y];
    const code=([x,y])=>x*size+y;
    const A=V.map(x=>t([x,0])), B=new Set(V.map(x=>code(t([x,D[x]]))));
    const ok=A.every(p=>B.has(code(u(p))));
    assert.equal(ok,V.every(x=>D[D[x]]===0));
    if(ok) {
      const kernel=V.filter(x=>!D[x]).length;
      assert(kernel*kernel>=size);
      accepted++;
    } else excluded++;
  }
}
assert(excluded>0);
console.log("Graph calculation", {all,cubic,accepted,excluded});

// Model S/C in Directions §6. Three central coordinates record the common
// quaternion sign and two independent tweaks to the squares of the generators.
// The normal subgroup W is the top two bits. Multiplication is a central extension
// of the additive group of the bottom two bits by the three central bits.
{
  const S=range(32), W=[0,8,16,24], x=4;
  function mult(a,b) {
    const i=a&1,j=(a>>1)&1,k=b&1,l=(b>>1)&1;
    const c=(i*k)^(j*l)^(j*k);
    return a^b^(c<<2)^((i*k)<<3)^((j*l)<<4);
  }
  for(const a of S) {
    assert.equal(mult(a,0),a);assert.equal(mult(0,a),a);
    assert(S.some(b=>mult(a,b)===0&&mult(b,a)===0));
    for(const b of S) for(const c of S)
      assert.equal(mult(mult(a,b),c),mult(a,mult(b,c)));
  }
  const invol=S.filter(a=>a&&mult(a,a)===0);
  assert.equal(invol.length,7);
  assert.deepEqual(invol,S.filter(a=>a&&(a&3)===0));
  for(const a of invol) for(const b of S) assert.equal(mult(a,b),mult(b,a));
  const roots=y=>S.filter(a=>mult(a,a)===y);
  assert.equal(roots(x).length,0);
  const directions=new Set();
  for(const p of W.slice(1)) {
    const r=roots(mult(x,p));
    assert.equal(r.length,8);
    assert(r.every(a=>(a&3)===(r[0]&3)));
    directions.add(r[0]&3);
  }
  assert.deepEqual([...directions].sort(),[1,2,3]);
  assert.deepEqual(invol.filter(a=>!W.includes(a)&&!roots(a).length),[x]);
  console.log("Order-32 quotient", {associativity:32**3,involutions:invol.length,directions:directions.size});
}

// The two nonzero variables in the commutator pairing of Directions §2 have
// the same order-three action kernel. Check all nonsingular bilinear pairings
// W x Q -> F2^2 of rank-two binary spaces and all invertible changes of basis.
{
  const V=range(4), non=V.slice(1), GL=[];
  for(const x of non) for(const y of non) if(x!==y) GL.push([0,x,y,x^y]);
  let pairings=0,stabilizers=0;
  for(const first of GL) for(const second of GL){
    const f=[V.map(()=>0),first,second,V.map(x=>first[x]^second[x])];
    if(non.some(x=>!f[3][x])) continue;
    pairings++;
    const preserving=[];
    for(const a of GL) for(const b of GL){
      if(!non.every(x=>non.every(y=>f[a[x]][b[y]]===f[x][y]))) continue;
      assert.equal(non.every(k=>a[k]===k),non.every(k=>b[k]===k));
      preserving.push([a,b]);stabilizers++;
    }
    assert.equal(preserving.length,3);
    for(const j of [0,1]) assert.equal(new Set(preserving.map(p=>p[j][1])).size,3);
  }
  assert(pairings>0);
  console.log("Commutator pairings", {pairings,stabilizers});
}

// Dihedral group of order 4d, written r^i x^e. Check actual products and
// the orbit condition for every possible length dividing d through 1024.
{
  let odd=0,even=0,orbits=0;
  for(let d=1;d<=1024;d++){
    const m=2*d;
    const mult=([a,b],[c,e])=>[(m+a+(b?-c:c))%m,b^e];
    const power=n=>[(m+n%m)%m,0];
    const x=[0,1],z=mult(x,power(1)),v=power(d);
    const conj=(a,n)=>mult(mult(power(-n),a),power(n));
    assert.deepEqual(mult(x,z),power(1));
    if(d%2){
      assert.deepEqual(conj(x,(1+d)/2),mult(z,v));odd++;
    } else even++;
    for(let l=1;l<=d;l++) if(d%l===0){
      const fixed=range(l).filter(h=>(2*h)%l===0);
      assert.equal(fixed.length===1,l%2===1);
      if(fixed.length!==1 || d%2) continue;
      const zp=mult(x,power(l));
      assert.deepEqual(conj(z,(l-1)/2),zp);
      assert.deepEqual(mult(mult(x,zp),mult(x,zp)),power(2*l));
      assert.equal(d%(2*l),0);orbits++;
    }
  }
  console.log("Dihedral cases", {odd,even,orbits});
}
