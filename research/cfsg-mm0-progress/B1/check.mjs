// Run "node check.mjs". No dependencies or network access.
// These are arithmetic and group-data checks, not a proof assistant.
import { strict as assert } from "node:assert";

// Rational functions of a single variable with BigInt polynomials in
// ascending order. The input denominators are products and sums of
// nonnegative polynomials. A polynomial with nonnegative coefficients
// and a strictly positive constant is positive on the nonnegative ray.
function plus(a, b) {
  return Array.from({ length: Math.max(a.length, b.length) },
    (_, i) => (a[i] ?? 0n) + (b[i] ?? 0n));
}
function times(a, b) {
  const c = Array(a.length + b.length - 1).fill(0n);
  a.forEach((v, i) => b.forEach((w, j) => c[i+j] += v*w));
  return c;
}
const neg = a => a.map(v => -v);
const asRF = a => typeof a === "number" ? [[BigInt(a)], [1n]] : a;
const add = (...args) => args.map(asRF).reduce(([a,b],[c,d]) =>
  [plus(times(a,d),times(c,b)), times(b,d)]);
const mul = (...args) => args.map(asRF).reduce(([a,b],[c,d]) =>
  [times(a,c), times(b,d)]);
const sub = (a,b) => add(a,mul(-1,b));
const div = (a,b) => mul(a, [...asRF(b)].reverse());
const t = [[0n,1n],[1n]];
const positivePoly = p => p[0] > 0n && p.every(v=>v>=0n);
let symbolic = 0;
function positive([a,b]) {
  assert(positivePoly(a) && positivePoly(b));
  ++symbolic;
}
function equal(a,b) {
  const [n,d] = sub(a,b);
  assert(n.every(x => x===0n) && positivePoly(d));
  ++symbolic;
}

// Each equality is a coefficient-by-coefficient identity, not interpolation.
{
  const e = add(3,t), D = add(mul(2,e),1), F = add(mul(4,e),2);
  const U = add(div(1,e),div(sub(e,1),F),mul(div(add(F,1),F),div(e,D)));
  positive(sub(1,U));
  equal(mul(sub(1,U),e,F,D),
        add(mul(2,e,e,e),mul(-2,e,e),mul(-5,e),-2));
  const A=D, R=div(add(A,2),add(A,1));
  const U0=add(div(2,A),div(sub(e,1),add(A,1)),mul(R,div(e,A)));
  equal(sub(U0,1),div(1,mul(A,add(A,1))));
  positive(sub(1,sub(U0,div(1,add(A,1)))));
  positive(sub(1,sub(U0,div(4,mul(add(A,1),add(A,3))))));
  const special=add(div(2,11),div(4,12),mul(div(17,16),div(5,11)));
  equal(special,div(527,528));
  positive(sub(1,special));
  const oddSolutions = [1,2,4].filter(v=>v%2===0 && (2+4/v)%2===1);
  assert.deepEqual(oddSolutions,[4]);
}
{
  const e=add(7,t), A=add(mul(2,e),1), R=div(add(A,2),add(A,1));
  const U=add(div(1,e),div(sub(e,1),add(A,1)),
    mul(R,sub(div(e,A),div(2,mul(9,A)))));
  positive(sub(1,U));
  equal(mul(sub(U,1),A,add(A,1)),sub(add(3,div(2,e)),div(mul(2,add(A,2)),9)));
}
console.log("Exact polynomial identities and strict inequalities:", symbolic);

// Check the local minimization with two entries k+1,k and a nonlinear
// pair c,c. Numerators and denominators are cross-multiplied exactly.
let projections=0;
for(let e=3;e<=199;e+=2) {
  const A=2*e+1;
  for(let d=3;d*d<=A;d+=2) for(let k=-4;k<=4;k++) for(let c=-12;c<=12;c++) {
    const w=2*k+1;
    const den=A+2*e*d*d;
    const num=den*((k+1)**2+k*k+2*c*c)-e*(w+2*d*c)**2;
    const completed=(A+w*w)*den+4*(c*A-d*e*w)**2;
    assert(Number.isSafeInteger(completed));
    assert.equal(2*A*num,completed);
    assert(9*A*num>=(9*(e+1)+2)*den);
    ++projections;
  }
}
console.log("Nonlinear projection instances:", projections);

let parity=0;
for(let k=-5;k<=5;k++) for(let l=-5;l<=5;l++)
  for(let y=-5;y<=5;y++) for(let z=-5;z<=5;z++) {
    const principalAndTwoPairs = 1+(k+1)*y+k*y+z*(l+1)+z*l;
    if(principalAndTwoPairs%2===0) {
      assert.equal(Math.abs((y+z)%2),1);
      if(y===0) assert(z*z>=1);
    }
    ++parity;
  }
console.log("Parity instances:",parity);

// Exact small cyclotomic calculations. Coefficients are stored in
// Z[X]/(X^p-1), with equality tested modulo 1+X+...+X^(p-1).
const range = n => Array.from({length:n}, (_,i)=>i);
const mod=(x,p)=>((x%p)+p)%p;
const zero = p => Array(p).fill(0);
const pair=(u,v)=>u.map((a,i)=>a+v[i]);
const diff=(u,v)=>u.map((a,i)=>a-v[i]);
function scalar(poly,x) {
  assert(poly.every(Number.isSafeInteger));
  assert.equal(poly[0]-poly[1],x);
  assert(poly.slice(1).every(c=>c===poly[1]));
}
function hermitian(U,V,p) {
  const a=zero(p);
  for (let x=0;x<U.length;x++) {
    for(let i=0;i<p;i++) for(let j=0;j<p;j++) a[mod(i-j,p)] += U[x][i]*V[x][j];
  }
  return a;
}
const key = v=>v.join(",");
function cart(p,d) {
  return range(p**d).map(n=>range(d).map(i=>Math.floor(n/p**i)%p));
}
function orbit(rep,action,e) {
  let x=rep;
  const out=[];
  for(let k=0;k<e;k++) {
    out.push(key(x));
    x=action(x);
  }
  assert.equal(key(x),key(rep));
  assert.equal(new Set(out).size,e);
  return out;
}
function checkKernel({name,p,e,A,points,product,act,labels,actLabel,dual,degree,exponent}) {
  const h=points.length;
  const pointIndex=new Map(points.map((v,i)=>[key(v),i]));
  const image=points.map(x=>pointIndex.get(key(act(x))));
  assert.equal(image[0],0);
  assert.equal(new Set(image).size,h);
  points.slice(1).forEach(x=>orbit(x,act,e));
  // Exhaustively check the action on every multiplication-table entry.
  for(const x of points) for(const y of points) {
    const i=pointIndex.get(key(product(x,y)));
    assert.equal(image[i],pointIndex.get(key(product(act(x),act(y)))));
  }
  // The supplied character lists omit the principal character.
  const reps=new Map();
  const seen=new Set();
  let squareSum=1, linear=1;
  for(const a of labels) {
    const d=degree(a);
    squareSum+=d*d;
    if(d===1) ++linear;
    const values=points.map(x=>{
      const f=zero(p), u=exponent(a,x);
      if(u!==null) f[u]=d;
      return f;
    });
    assert(!reps.has(key(a)));
    reps.set(key(a),values);
    scalar(values.reduce(pair),0);
  }
  assert.equal(squareSum,h);
  assert.equal(linear,A);
  const rows=[];
  for(const a of labels) {
    const w=reps.get(key(a)), v=reps.get(key(actLabel(a)));
    for(let x=0;x<h;x++) assert.deepEqual(w[image[x]],v[x]);
    for(const b of labels)
      scalar(hermitian(w,reps.get(key(b)),p),key(a)===key(b)?h:0);
    if(seen.has(key(a))) continue;
    const ids=orbit(a,actLabel,e);
    assert(!ids.includes(key(dual(a))));
    for(const id of ids) seen.add(id);
    const d=degree(a), vals=ids.map(id=>reps.get(id));
    const alpha=points.map((_,x)=>{
      const z=vals.map(row=>row[x]).reduce(pair);
      z[0]-=e*d;
      return z;
    });
    scalar(alpha[0],0);
    scalar(alpha.reduce(pair),-h*e*d);
    rows.push({a,ids,d,alpha});
  }
  assert.equal(seen.size,labels.length);
  for(const a of rows) {
    const b=rows.find(r=>r.ids.includes(key(dual(a.a))));
    assert(b && b!==a);
    const minus=a.alpha.map((u,x)=>diff(u,b.alpha[x]));
    scalar(hermitian(minus,minus,p),2*h*e);
    for(const c of rows) {
      const ip=hermitian(a.alpha,c.alpha,p);
      scalar(ip,h*e*((a===c?1:0)+e*a.d*c.d));
    }
  }
  const r=rows.filter(a=>a.d===1).length;
  assert.equal(r*e,A-1);
  console.log(name, {h,A,e,linearOrbits:r,nonlinearOrbits:rows.length-r});
}

for (const [p,e,r] of [[7,3,2],[11,5,3],[13,3,3],[19,9,4],[31,5,2]]) {
  const points=cart(p,1);
  checkKernel({name:"C"+p,p,e,A:p,points,labels:points.slice(1),
    product:([x],[y])=>[(x+y)%p],act:([x])=>[x*r%p],
    actLabel:([a])=>[a*r%p],dual:([a])=>[p-a],degree:()=>1,
    exponent:([a],[x])=>a*x%p});
}
{
  // UT(3,7) with diagonal action. Nonlinear central characters
  // are the degree-seven Schrödinger traces.
  const p=7,r=2, points=cart(p,3);
  const labels=points.filter(([a,b,c])=>c ? !a&&!b : a||b);
  const act=([a,b,c])=>[a*r%p,b*r%p,c*r*r%p];
  checkKernel({name:"Heisenberg(7)",p,e:3,A:49,points,labels,
    product:([x,y,z],[u,v,w])=>[(x+u)%p,(y+v)%p,(z+w+x*v)%p],
    act,actLabel:act,dual:a=>a.map(x=>mod(-x,p)),
    degree:([,,c])=>c?p:1,
    exponent:([a,b,c],[x,y,z])=>c?(x||y?null:c*z%p):(a*x+b*y)%p});
}
{
  // V x wedge^2 V over F3, V=F27. A is multiplication by a root of
  // t^3-t-1. Its order is 13 and its exterior square is A^(-t).
  // This is the smallest nonlinear instance with A=2e+1 used here.
  const p=3, V=cart(p,3), points=cart(p,6);
  const plusV=(x,y)=>x.map((a,i)=>mod(a+y[i],3));
  const negV=x=>x.map(a=>mod(-a,3));
  const dot=(x,y)=>x.reduce((s,a,i)=>s+a*y[i],0)%3;
  const cross=([a,b,c],[x,y,z])=>[b*z-c*y,c*x-a*z,a*y-b*x].map(u=>mod(u,3));
  const A=([x,y,z])=>[z,(x+z)%3,y];
  const AT=([x,y,z])=>[y,z,(x+y)%3];
  const invA=([x,y,z])=>[mod(y-x,3),z,x];
  const invAT=([x,y,z])=>[mod(z-x,3),x,y];
  const labels=V.slice(1).flatMap(u=>[-1,0,1,2].map(l=>[...u,l]));
  checkKernel({name:"V x wedge^2(V)",p,e:13,A:27,points,labels,
    product:(a,b)=>[...plusV(a.slice(0,3),b.slice(0,3)),
      ...plusV(plusV(a.slice(3),b.slice(3)),cross(a,b))],
    act:x=>[...A(x),...invAT(x.slice(3))],
    actLabel:a=>[...(a[3]===-1?AT(a):invA(a)),a[3]],
    dual:a=>[...negV(a.slice(0,3)),a[3]],
    degree:a=>a[3]===-1?1:3,
    exponent:(a,x)=>{
      if(a[3]===-1) return dot(a.slice(0,3),x);
      const t=[0,1,2].find(k=>a.slice(0,3).every((v,j)=>v*k%3===x[j]));
      if(t===undefined) return null;
      return (dot(a.slice(0,3),x.slice(3))+a[3]*t)%3;
    }});
}
{
  // An ambient group with a proper normalizer of a TI subgroup.
  // V is the zero-sum subspace of F3^7. On the seven coordinates
  // C7:C3 acts by j -> a + 2^b j (mod 7). In V : (C7:C3) the
  // subgroup H of pure translations of coordinate indices has order 7.
  const V=cart(3,6).map(v=>[...v,mod(-v.reduce((x,y)=>x+y),3)]);
  const n=V.length*21, counts=new Map(), sets=new Set();
  let normalizer=0;
  for(const v of V) for(let a=0;a<7;a++) for(let b=0;b<3;b++) {
    // Conjugating h^i by (v,a,b) shifts indices by k=2^b i.
    const row=[];
    let intersection=0;
    for(let i=1;i<7;i++) {
      const k=2**b*i%7;
      const w=v.map((x,j)=>mod(x-v[mod(j-k,7)],3));
      if(w.every(x=>x===0)) intersection++;
      const id=key([...w,k]);
      row.push(id);
      const record=counts.get(id)??zero(7);
      record[i]++;
      counts.set(id,record);
    }
    assert(intersection===0 || intersection===6);
    if(intersection) normalizer++;
    sets.add(row.sort().join("/"));
  }
  assert.equal(normalizer,21);
  assert.equal(sets.size,n/normalizer);
  assert.equal(counts.size,6*sets.size);
  const induced=[];
  for(const v of counts.values()) {
    assert.equal(v.reduce((x,y)=>x+y),normalizer);
    assert(v.every(r=>r%7===0));
    const coeff=v.map(r=>r/7);
    coeff[0]-=3;
    induced.push(coeff);
  }
  scalar(hermitian(induced,induced,7),4*n);
  scalar(induced.reduce(pair),-n);
  console.log("Proper TI example:",{n,normalizer,conjugates:sets.size,support:counts.size});
}
console.log("B1 finite calculations passed. The residual universal implication remains open.");
