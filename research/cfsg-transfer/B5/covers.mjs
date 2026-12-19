// B5 local checks. No dependencies beyond Node. All permutations compose right to left.
import assert from 'node:assert/strict';

function closure(identity,generators,mul,key=String,limit=100000) {
  const all=[identity], map=new Map([[key(identity),identity]]);
  for (const g of all) for (const x of generators) {
    const y=mul(g,x), k=key(y);
    if (!map.has(k)) { all.push(y); map.set(k,y); assert(all.length<=limit); }
  }
  return all;
}
const range=n=>Array.from({length:n},(_,i)=>i);
const perm=(g,h)=>h.map(x=>g[x]);
function cycle(n,...cycles) {
  const v=range(n);
  for (const a of cycles) a.forEach((i,j)=>v[i]=a[(j+1)%a.length]);
  return v;
}
const eq=(a,b)=>String(a)===String(b);
const same=(a,b)=>a.length===b.length&&a.every((x,i)=>x===b[i]);
function order(x,one,mul,limit=100) {
  let v=one;
  for(let i=1;i<=limit;i++) {v=mul(v,x);if(eq(v,one))return i;}
  assert.fail("order exceeds bound");
}

// Native M11 as in the pinned CFSG/Blueprint/NativeSporadic.lean, zero-based.
{
  const one=range(11), gs=[cycle(11,[1,9],[3,10],[4,6],[7,8]),cycle(11,[0,3,2,7],[1,4,5,8])];
  const group=closure(one,gs,perm);
  assert.equal(group.length,7920);
  let Q=null,P=null;
  const order4=group.filter(x=>order(x,one,perm)===4);
  for (const a of order4) {
    const z=perm(a,a);
    const b=order4.find(b=>same(perm(b,b),z)&&same(perm(b,a),perm(perm(a,b),z)));
    if (b) {
      Q=closure(one,[a,b],perm); assert.equal(Q.length,8);
      assert.equal(Q.filter(x=>order(x,one,perm)===2).length,1);
      const marks=new Set(Q.map(String));
      for (const g of group) {
        if(marks.has(String(g))||!marks.has(String(perm(g,g))))continue;
        const inv=range(11).map(i=>g.indexOf(i));
        if (!Q.every(x=>marks.has(String(perm(perm(inv,x),g))))) continue;
        P=closure(one,[a,b,g],perm);assert.equal(P.length,16);
        const code=x=>x.map(i=>i.toString(16)).join('');
        console.log("Native M11: quaternion generators",code(a),code(b),"Sylow extension",code(g));
        break;
      }
      if(P)break;
    }
  }
  assert(P&&group.length/P.length%2===1);
  const invol=P.filter(g=>order(g,one,perm)===2);
  assert.equal(invol.length,5);
  assert(invol.some(a=>invol.some(b=>!same(a,b)&&same(perm(a,b),perm(b,a)))));
  console.log("Native M11: order",group.length,"Sylow order",P.length,"Sylow involutions",invol.length);
}

// Signed subset algebra over F7. Products are sparse to keep full enumeration short.
const neg=a=>a.map(x=>(7-x)%7);
function cliff(a,b) {
  const c=new Uint8Array(a.length);
  for(let i=0;i<a.length;i++) if(a[i])for(let j=0;j<b.length;j++) if(b[j]){
    let parity=0;
    for(let x=i;x;x&=x-1)for(let y=j&((x&-x)-1);y;y&=y-1)parity^=1;
    c[i^j]=(c[i^j]+(parity?6:1)*a[i]*b[j])%7;
  }
  return c;
}
function spin(n) {
  const one=new Uint8Array(1<<n);one[0]=1;
  const unit=range(n).map(i=>{const e=new Uint8Array(1<<n);e[1<<i]=1;return e;});
  function v(i,j) {
    const x=new Uint8Array(one.length);
    x[1<<i]=5; x[1<<j]=2;
    assert(same(cliff(x,x),one));
    for(let k=0;k<n;k++)
      assert(same(neg(cliff(cliff(x,unit[k]),x)),unit[k===i?j:k===j?i:k]));
    return x;
  }
  const gens=range(n-2).map(i=>({c:cliff(v(0,1),v(1,i+2)),p:cycle(n,[0,1,i+2])}));
  const mul=(a,b)=>({c:cliff(a.c,b.c),p:perm(a.p,b.p)});
  const identity={c:one,p:range(n)};
  const all=closure(identity,gens,mul,a=>a.c+"|"+a.p);
  assert.equal(all.length,[0,0,0,0,0,120,720,5040][n]);
  const proj=new Map();
  for(const a of all){
    if(proj.has(String(a.p)))assert(same(neg(a.c),proj.get(String(a.p)).c));
    else proj.set(String(a.p),a);
    if(order(a.p,identity.p,perm)===2)assert(same(cliff(a.c,a.c),neg(one)));
  }
  assert.equal(proj.size*2,all.length);
  console.log("Spin A"+n+":",all.length,"elements over",proj.size,"permutations");
  return {all,proj,gens,mul,identity};
}
const spin5=spin(5);spin(6);spin(7);

// An explicit transport over A5 from section 1 of Quaternion.md.
// Model identification from the B3 q=5 pair. Multiplication on the double cover
// is computed directly. The transfer is constructed without a global isomorphism.
const xy=[[0,1,4,0],[0,1,4,1]],XY=[[0,2,1,4,3],[1,3,2,0,4]];
function matrix([a,b,c,d],[e,f,g,h]){return [(a*e+b*g)%5,(a*f+b*h)%5,(c*e+d*g)%5,(c*f+d*h)%5];}
const leftOne={m:[1,0,0,1],p:range(5)};
const leftMul=(a,b)=>({m:matrix(a.m,b.m),p:perm(a.p,b.p)});
const left=closure(leftOne,xy.map((m,i)=>({m,p:XY[i]})),leftMul,a=>a.m+"|"+a.p);
assert.equal(left.length,120); assert.equal(new Set(left.map(a=>String(a.m))).size,120);
const four=closure(range(5),[cycle(5,[0,1],[2,3]),cycle(5,[0,2],[1,3])],perm);
const isSylow=a=>four.some(p=>same(p,a.p));
const pairs=left.flatMap(l=>spin5.all.filter(r=>same(l.p,r.p)).map(r=>({l,r})));
assert.equal(pairs.length,240);
const mul=(a,b)=>({l:leftMul(a.l,b.l),r:spin5.mul(a.r,b.r)});
const key=a=>a.l.m+"|"+a.r.c;
const id={l:leftOne,r:spin5.identity};
const B=pairs.filter(a=>isSylow(a.l));assert.equal(B.length,16);
const local=closure(id,[1,2].map(i=>B.find(a=>same(a.l.p,four[i]))),mul,key);
assert.equal(local.length,8);
assert.equal(new Set(local.map(g=>String(g.l.m))).size,8);
assert.equal(new Set(local.map(g=>String(g.r.c))).size,8);
const graph=new Set(local.map(key));
const f=a=>graph.has(key(a))?0:1;
for(const a of B)for(const b of B)assert.equal(f(mul(a,b)),f(a)^f(b));
const rep=[],coset=new Map();
for(const a of pairs)if(!coset.has(key(a))){
  rep.push(a);
  for(const b of B){
    const k=key(mul(b,a));
    assert(!coset.has(k));coset.set(k,{value:f(b),index:rep.length-1});
  }
}
assert.equal(rep.length,15);
const kernel=[];
for(const x of pairs){
  const decomposition=rep.map(a=>coset.get(key(mul(a,x))));
  assert.equal(new Set(decomposition.map(y=>y.index)).size,rep.length);
  if(!decomposition.reduce((v,y)=>v^y.value,0))kernel.push(x);
}
assert.equal(kernel.length,120);
const lift=new Map(kernel.map(x=>[String(x.l.m),x.r.c]));
assert.equal(lift.size,120);
assert.equal(new Set(kernel.map(x=>String(x.r.c))).size,120);
for(const a of kernel)for(const b of kernel){
  const c=mul(a,b);
  assert(same(c.r.c,lift.get(String(c.l.m))));
}
console.log("Odd-index transfer: 16-element preimage, 15 cosets, 14400 transported products");

// Test the divisibility obstruction for cyclic and alternating pair weights.
let weights=0;
for(let p=3;p<80;p+=2)if(!range(p).some(d=>d>=2&&p%d===0)){
  for(let f=1;f<=24;f++)for(let i=0;i<f;i++)for(let j=i+1;j<f;j++){
    const u=BigInt(p);
    const allowed=(2n*(u**BigInt(i)+u**BigInt(j)))%(u**BigInt(f)-1n)===0n;
    assert.equal(allowed,p===3&&f===2);weights++;
  }
}
console.log("Odd-centre torus weights:",weights,"tests, only q=9 survives");
