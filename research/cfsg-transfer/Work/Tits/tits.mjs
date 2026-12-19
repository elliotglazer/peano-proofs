// The Tits centralizer in the numbered 26-dimensional representation over F2.
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {readFileSync} from 'node:fs';
function read(file,expected){
  const data=readFileSync(new URL('../../'+file,import.meta.url),'utf8').replaceAll('\r\n','\n');
  assert.equal(createHash('sha256').update(data).digest('hex'),expected);
  return JSON.parse(data).F4;
}
const full=read('B4/data/half-certificate.json','95a23847d17ec0a7e354429c29de481523b7df120baf4f2513c40bc1ff0ec7d0');
const small=read('B6/half-data.json','2d32474f65c8df3663b4d2866001be7f04206c1e12e3e800ac0561ae272c964b');
for(const [k,v] of Object.entries(small))assert.deepEqual(v,full[k]);
assert.deepEqual([full.n,full.p,full.exponents],[26,2,[1,1,2,2]]);
const range=n=>Array.from({length:n},(_,j)=>j);
const I=range(26).map(j=>1<<j);
const key=g=>g.join(',');
const eq=(a,b)=>a.length===b.length&&a.every((x,j)=>x===b[j]);
const mul=(...factors)=>factors.reduce((a,b)=>a.map(u=>{
  let v=0;
  while(u){const bit=u&-u; v^=b[31-Math.clz32(bit)]; u-=bit;}
  return v;
}));
function power(g,n){let h=I;for(let j=0;j<n;j++)h=mul(h,g);return h;}
function hasOrder(g,n){
  let h=I;
  for(let i=1;i<=n;i++){h=mul(h,g);if(eq(h,I))return n===i;}
  return false;
}
const inv4=g=>power(g,3);
const commutes=(g,h)=>eq(mul(g,h),mul(h,g));
const atOne=(i,sign)=>{
  const list=full.roots.filter(([t,j])=>t===sign&&j===i);
  assert.equal(list.length,1);
  const rows=I.map(()=>0);
  for(const part of list[0].slice(2))for(const [u,v,c] of part)rows[u]^=(c&1)<<v;
  assert(hasOrder(rows,2));
  return rows;
};
const x=range(4).map(i=>atOne(i,1)),w=x.map((a,i)=>mul(a,atOne(i,-1),a));
const s=mul(x[0],x[3]),r=mul(x[1],x[2],w[2],x[1],w[2]);
const S=mul(w[0],w[3]),R=mul(w[1],w[2],w[1],w[2]);
const gens=[s,r,S,R],parity=[0,1,0,0];
const A=mul(s,S),B=mul(s,r,R,r,s);
const tests=[[A,3],[B,5],[mul(A,B),13],[mul(A,A,B),12],
  [mul(r,r,S,R),13],[mul(s,r,r,R,S,R),13]];
assert(gens.every((g,i)=>hasOrder(g,[2,4,2,2][i])));
for(const [g,n] of tests)assert(hasOrder(g,n));
console.log('Generators s r S R: 2 4 2 2. Order tests:',tests.map(t=>t[1]).join(' '));

// The rank-one Bruhat identity holds over the Laurent polynomial ring.
// Compare coefficients in x_i(t)w_i + y_i(1/t)h_i(t)x_i(1/t).
function rankOne(i,diagonalSign=1){
  const f=s=>full.roots.find(([t,j])=>t===s&&j===i).slice(2).map(part=>{
    const m=I.map(()=>0);
    for(const [a,b,c] of part)m[a]^=(c&1)<<b;
    return m;
  });
  const x=f(1),y=f(-1),diff=new Map();
  function add(d,m){
    if(!diff.has(d))diff.set(d,I.map(()=>0));
    const v=diff.get(d);
    for(let j=0;j<26;j++)v[j]^=m[j];
  }
  for(const [j,a] of x.entries())add(j,mul(a,w[i]));
  for(const [j,b] of y.entries())for(const [k,a] of x.entries())
    for(let r=0;r<26;r++){
      const ba=b.map(t=>(t&(1<<r))?a[r]:0);
      add(diagonalSign*full.weights[r][i]-j-k,ba);
    }
  return [...diff.values()].every(row=>row.every(v=>v===0));
}
assert(range(4).every(i=>rankOne(i)));
assert(!rankOne(0,-1));
console.log('Four Laurent identities. Rejected reversed diagonal.');

// Reverse the numbered diagram on both positive subdiagrams.
function fixedRow(letters,expected){
  const all=new Set(),fixed=new Set();
  for(const m of range(1<<letters.length)){
    const product=letters=>mul(I,...letters.filter((_,j)=>m&(1<<j)));
    const h=product(letters);
    all.add(key(h));
    if(eq(h,product(letters.map((_,j)=>letters[j^1]))))fixed.add(key(h));
  }
  assert.equal(all.size,1<<letters.length);
  assert.deepEqual(fixed,new Set(expected.map(key)));
  return fixed.size;
}
assert(eq(mul(w[3],w[0]),S));
assert(eq(mul(w[2],w[1],w[2],w[1]),R));
const ends=fixedRow([x[0],x[3]],[I,s]);
const middle=fixedRow([x[1],x[2],mul(w[2],x[1],w[2]),mul(w[1],x[2],w[1])],[I,r,mul(r,r),inv4(r)]);
console.log('Fixed positive rows:',ends,middle);

// Each positive row is a conjugate under an alternating prefix of S,R.
const u=[];
let prefix=I,suffix=I;
for(let i=0;i<8;i++){
  assert(eq(mul(prefix,suffix),I));
  u.push(mul(prefix,i%2?r:s,suffix));
  const d=i%2?R:S;
  prefix=mul(prefix,d);
  suffix=mul(d,suffix);
}
const z=mul(u[3],u[3]);
assert(hasOrder(z,2));
const rows=[...u,R],symbols=rows.map((_,i)=>i%2);
assert(rows.every(a=>commutes(a,z))&&!commutes(S,z));

// Test all generator edges, including those outside the search tree.
function labelled(generators,labels,limit){
  const list=[I],bits=new Map([[key(I),0]]);
  for(const g of list){
    const bit=bits.get(key(g));
    for(const [i,y] of generators.entries()){
      const h=mul(g,y),k=key(h),b=bit^labels[i];
      if(!bits.has(k)){
        list.push(h);bits.set(k,b);
        assert(list.length<=limit);
      }else assert.equal(bits.get(k),b,'inconsistent parity');
    }
  }
  assert.equal(list.length,limit);
  return {list,bits};
}
const upper=labelled(u,symbols,4096),C=labelled(rows,symbols,20480);
const chi=g=>{const a=C.bits.get(key(g));assert.notEqual(a,undefined);return a;};
for(const g of upper.list)assert.equal(chi(g),upper.bits.get(key(g)));
console.log('U',upper.list.length,'centralizer',C.list.length,'labelled products',C.list.length*rows.length);

// Exhaust the conjugates. Check that each return lies in C and has
// its prescribed value there. The matrices T[i] conjugate z to orbit[i].
const orbit=[z],index=new Map([[key(z),0]]),T=[I],back=[I],bit=[0];
function edge(returnMatrix,d){assert.equal(chi(returnMatrix),d,'wrong return bit');}
for(const [i,v] of orbit.entries())for(const [a,g] of gens.entries()){
  const y=mul(g,v,inv4(g)),k=key(y),t=mul(g,T[i]),p=bit[i]^parity[a];
  if(!index.has(k)){
    index.set(k,orbit.length);
    orbit.push(y);T.push(t);back.push(mul(back[i],inv4(g)));bit.push(p);
    assert(orbit.length<=1755);
  }
  const j=index.get(k);
  edge(mul(back[j],t),bit[j]^p);
}
assert.equal(orbit.length,1755);
assert.equal(orbit.length*C.list.length,8775*4096);
console.log('Conjugates',orbit.length,'returns',orbit.length*4,'full group',orbit.length*C.list.length);

const D=C.list.filter(g=>!chi(g)),V=upper.list.filter(g=>!chi(g));
assert.deepEqual([D.length,V.length],[10240,2048]);
const representatives=[],block=new Map();
for(const g of D)if(!block.has(key(g))){
  const i=representatives.length;
  representatives.push(g);
  for(const v of V){
    const k=key(mul(g,v));
    assert(!block.has(k));
    block.set(k,i);
  }
}
assert.equal(representatives.length,5);
const act=g=>representatives.map(h=>block.get(key(mul(g,h))));
const image=new Set(),J=[];
for(const g of D){
  const p=act(g);
  assert(p.every(x=>x!==undefined)&&new Set(p).size===5);
  image.add(key(p));
  if(eq(p,range(5)))J.push(g);
}
assert.equal(image.size,20);
assert.equal(J.length,512);
console.log('Even part',D.length,'Sylow 2',V.length,'quotient',image.size,'kernel',J.length);

const a=u[0],b=mul(u[3],u[1]),c=u[6];
assert([a,b,c].every(h=>J.some(j=>eq(h,j))&&eq(power(h,4),I)));
const ab=mul(a,b,inv4(a),inv4(b));
assert(!commutes(ab,c));
assert.equal(chi(B),0);
assert(J.some(h=>eq(h,z)));
const fixed=J.filter(h=>commutes(h,B));
assert.deepEqual(new Set(fixed.map(key)),new Set([key(I),key(z)]));
console.log('Noncentral commutator in kernel. Five-fixed elements: 1 and z.');

// Distinguish centralization in the full and derived groups, and
// explicitly test rejection of a bad return and a wrong root label.
assert.equal(chi(r),1);
assert(!C.bits.has(key(S)));
assert.throws(()=>edge(r,0),/wrong return bit/);
assert.throws(()=>labelled(rows,symbols.map((x,i)=>i===0?1:x),20480),/inconsistent parity/);
assert(!eq(act(B),range(5)));
assert(!hasOrder(mul(A,A,B),13));
console.log('Rejected incorrect return bit, row bit, kernel entry and product order.');
