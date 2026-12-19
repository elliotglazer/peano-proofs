// Independent finite checks of the identities and geometry in Alternating.md.
// All permutations use (p q)(x) = p(q(x)). No packages or network.
import assert from "node:assert/strict";

const seq = n => Array.from({length:n}, (_,i)=>i);
const id = n => seq(n);
function cycle(n,...c) {
  let p=id(n);
  for(let i=0;i<c.length;i++) p[c[i]]=c[(i+1)%c.length];
  return p;
}
const mul = (p,q) => q.map(x=>p[x]);
const sq = p => mul(p,p);
const inv = p => {let a=[];p.forEach((x,i)=>a[x]=i);return a;};
const eq = (p,q) => p.every((x,i)=>x===q[i]);
const fixed = p => p.every((x,i)=>x===i);
const commute = (p,q) => eq(mul(p,q),mul(q,p));
const flips = (n,...pairs) => pairs.reduce((p,[a,b])=>mul(p,cycle(n,a,b)),id(n));
function even(p) {
  let k=0;
  for(let i=0;i<p.length;i++) for(let j=0;j<i;j++) k^=Number(p[i]<p[j]);
  return !k;
}
function* choose(xs,k) {
  if(!k) { yield []; return; }
  for(let i=0;i<=xs.length-k;i++)
    for(let rest of choose(xs.slice(i+1),k-1)) yield [xs[i],...rest];
}
function* permutations(xs) {
  if(!xs.length){yield [];return;}
  for(const x of xs) for(const ys of permutations(xs.filter(y=>y!==x))) yield [x,...ys];
}
function group(n,gens) {
  let todo=[id(n)],seen=new Set([String(todo[0])]);
  for(let p of todo) for(let q of gens) {
    let r=mul(p,q);
    if(!seen.has(String(r))) {todo.push(r);seen.add(String(r));}
  }
  return todo;
}
function pow(p,n) {
  let q=id(p.length);
  for(;n;n>>=1,p=sq(p)) if(n&1) q=mul(p,q);
  return q;
}
function moved(p){return p.reduce((s,x,i)=>s+(x!==i),0);}

let checks=0;
for(let n=7;n<=12;n++) {
  let T=Array.from(choose(seq(n),3));
  let neighbors=T.map(()=>new Set());
  for(let i=0;i<T.length;i++) for(let j=0;j<i;j++) {
    let s=T[i].filter(x=>T[j].includes(x)).length;
    let a=cycle(n,...T[i]), b=cycle(n,...T[j]);
    let adj=!commute(a,b)&&!fixed(pow(mul(a,b),5));
    assert.equal(adj,s===2);
    assert.equal(!commute(a,b)&&!fixed(pow(mul(a,sq(b)),5)),s===2);
    if(adj){neighbors[i].add(j);neighbors[j].add(i);}
    checks++;
  }
  for(let i=0;i<T.length;i++) for(let j of neighbors[i]) if(j<i){
    let pair=T[i].filter(x=>T[j].includes(x));
    let star=T.map((t,k)=>pair.every(x=>t.includes(x))?k:null).filter(x=>x!==null);
    assert.equal(star.length,n-2);
    let extra=[...neighbors[i]].filter(x=>neighbors[j].has(x)&&!star.includes(x));
    assert.equal(extra.length,2);
    assert(extra.every(x=>star.filter(y=>neighbors[x].has(y)).length===2));
  }
}
console.log("Triple adjacency and clique reconstruction:",checks,"unordered pairs, both orientations");

// Centralizers by propagation along generators on the orbits. This does not
// use the formula for their order. Images of a point force its entire orbit.
function centralizer(n,gens) {
  function search(p) {
    let x=p.indexOf(-1);
    if(x<0) return [p];
    let ans=[];
    for(let y=0;y<n;y++) {
      if(p.includes(y)) continue;
      let q=p.slice(), queue=[[x,y]], good=true;
      for(let [a,b] of queue) {
        if(q[a]===b) continue;
        if(q[a]>=0||q.includes(b)){good=false;break;}
        q[a]=b;
        for(let g of gens) queue.push([g[a],g[b]]);
      }
      if(good) ans.push(...search(q));
    }
    return ans;
  }
  return search(Array(n).fill(-1));
}
let central=0, exception=0;
for(let n=12;n<=28;n++) for(let k=1;k<=Math.floor(n/2);k++){
  let pairs=seq(k).map(i=>[2*i,2*i+1]),x=flips(n,...pairs);
  let gens=[];
  for(let j=1;j<k;j++) {
    gens.push(flips(n,pairs[0],pairs[j]));
    gens.push(flips(n,[0,2*j],[1,2*j+1]));
  }
  for(let j=2*k+1;j<n;j++) gens.push(flips(n,pairs[0],[2*k,j]));
  assert(gens.every(g=>even(g)&&commute(g,x)));
  let Z=centralizer(n,gens);
  assert.equal(Z.length,n-2*k===2?4:2);
  assert(Z.some(z=>eq(z,x)) && Z.some(fixed));
  if(Z.length===4){
    exception++;
    assert(Z.some(z=>moved(z)===2));
  }
  central++;
}
console.log("Even permutation centralizers:",central,"shapes including",exception,"exceptional two-letter remainders");

const fact=n=> n?BigInt(n)*fact(n-1):1n;
let cosets=0;
for(let n=3;n<=32;n++){
  let g=seq(n).slice(2).map(i=>cycle(n,0,1,i));
  let a=g.at(-1),old=g.slice(0,-1);
  let rep=[id(n),a,sq(a),...old.map(v=>mul(sq(a),v))];
  assert.equal(new Set(rep.map(x=>inv(x)[n-1])).size,n);
  for(let v of g) {
    assert(fixed(pow(v,3)));
    for(let w of g) if(w!==v) assert(fixed(sq(mul(v,w))));
    for(let r of rep) {
      let rv=mul(r,v);
      let t=rep.find(x=>inv(x)[n-1]===inv(rv)[n-1]);
      let u=mul(rv,inv(t));
      assert(even(u)&&u[n-1]===n-1);
      cosets++;
    }
  }
  for(let v of old){
    assert(eq(mul(a,v),mul(sq(v),sq(a))));
    assert(eq(mul(mul(sq(a),v),a),mul(mul(sq(v),sq(a)),v)));
    for(let u of old) if(v!==u) assert(eq(mul(v,u),mul(sq(u),sq(v))));
  }
  if(n<=8) assert.equal(BigInt(group(n,g).length),fact(n)/2n);
}
console.log("Coset transitions:",cosets,"through degree 32, groups enumerated through degree 8");
let overlap=0;
for(let m=12;m<=17;m++) {
  let n=m+4,D=seq(m-4),A=seq(4).map(i=>m+i),B=seq(4).map(i=>m-4+i);
  for(let K of choose(D.slice(2),4)){
    let s=flips(n,K.slice(0,2),K.slice(2));
    let U=D.filter(x=>!K.includes(x));
    assert(U.length>=4);
    for(let i of A) for(let j of B) {
      let p=cycle(n,0,1,i), q=cycle(n,0,1,j);
      assert(commute(s,p)&&commute(s,q)&&fixed(sq(mul(p,q))));
      overlap++;
    }
  }
  assert.equal(fact(n)/2n,3n*(fact(n)/(fact(m)*24n))*(4n*fact(m)));
}
console.log("Unused-four overlaps:",overlap,"at all thresholds m=12..17");

let doubles=[];
for(let S of choose(seq(8),4)) {
  let [a,b,c,d]=S;
  doubles.push(flips(8,[a,b],[c,d]),flips(8,[a,c],[b,d]),flips(8,[a,d],[b,c]));
}
let dbl=0,quad=0,other=0;
for(let p of doubles) for(let q of doubles) if(!eq(p,q)){
  let pq=mul(p,q);
  if(commute(p,q)) {
    assert([4,8].includes(moved(pq)));
    if(moved(pq)===8) {
      assert(p.every((x,i)=>x===i||q[i]===i));
      quad++;
    } else dbl++;
  } else other++;
}
console.log("Distinct ordered double products on 8 letters:",{dbl,quad,other});

let full=0;
for(let k=1;k<=11;k++){
  // The number is unchanged if each block is independently relabelled.
  let count=0;
  for(let i=0;i<3**k;i++){
    let v=0,j=i;
    for(let c=0;c<k;c++){v^=1+j%3; j=Math.trunc(j/3);}
    count+=+(v===0);
  }
  assert.equal(count,(3**k+3*(-1)**k)/4);
  if(k>=4) assert(count>3*(k-1));
  if(k===3) assert.equal(count,3*(k-1)); // threshold matters
  full+=3**k;
}
console.log("Full-support sums:",full,"including equality at three blocks");

let monomial=0,ones=0,threes=0;
for(let perm of permutations([0,1,2])) {
  let gl=Array.from(permutations([1,2,3]),p=>[0,...p]);
  for(let f of gl) for(let g of gl) for(let h of gl) {
    let r=[f,g,h];
    let a=seq(64).map(i=>r.reduce((v,row,j)=>v|(row[(i>>(2*j))&3]<<(2*perm[j])),0));
    let rank=6-Math.log2(a.filter((x,i)=>x===i).length);
    let active=r.filter((row,j)=>perm[j]!==j||!fixed(row)).length;
    if(rank===1){ones++;assert.equal(active,1);}
    if(rank===2&&fixed(pow(a,3))){threes++;assert.equal(active,1);}
    monomial++;
  }
}
console.log("Block monomial maps on 3 planes:",monomial,"rank one:",ones,"rank two of order three:",threes);

let patterns=0;
for(let b=16;b<=127;b++) {
  let k=Math.floor(b/4);
  function enumerate(d,left,rank,c) {
    if(2**d>left) {
      if(rank-(c[1]>0)>=2*k) {
        assert(c.slice(3).every(x=>!x));
        let r=c[1]||0,t=c[2]||0;
        assert((r===0&&t===k)||(r>0&&r+2*t===2*k+1));
        patterns++;
      }
      return;
    }
    for(let i=0;i*2**d<=left;i++){
      let copy=c.slice();copy[d]=i;
      enumerate(d+1,left-i*2**d,rank+i*d,copy);
    }
  }
  enumerate(1,b,0,[]);
}
console.log("Admissible maximal-rank orbit patterns through degree 127:",patterns);

let dihedral=0;
for(let m=2;m<=120;m++) {
  // order 2m dihedral action on itself, represented by (flip,rotation).
  const prod=([u,v],[a,b])=>[u^a,(v+(u?-b:b)+m)%m];
  const parse=x=>[+(x>=m),x%m];
  const reg=f=>seq(2*m).map(i=>{let [a,b]=prod(f,parse(i));return m*a+b;});
  let x=reg([1,0]), y=reg([1,1]), r=mul(x,y);
  const ck=(a,b,j)=>assert(eq(mul(mul(inv(pow(r,j)),a),pow(r,j)),b));
  if(m%2) ck(x,y,(m+1)/2);
  else {
    let e=m/2,w=pow(r,e);
    assert(!fixed(w)&&fixed(sq(w))&&commute(w,x)&&commute(w,y));
    ck(e%2?y:x,mul(x,w),Math.floor(e/2));
    ck(e%2?x:y,mul(y,w),Math.ceil(e/2));
  }
  dihedral++;
}
console.log("Dihedral product orders:",dihedral);
console.log("All alternating-branch checks passed.");
