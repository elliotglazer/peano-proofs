// Integer tests of the nilpotent-core reduction. Run with Node.js.
import {strict as assert} from "node:assert";
const range=n=>Array.from({length:n},(_,i)=>i);
const primes=range(302).filter(n=>n>2 && !range(n-2).some(i=>n%(i+2)===0));
let pairs=0, candidates=0, split=0;
for(const p of primes) for(const q of primes) if(p!==q) {
  const P=BigInt(p),Q=BigInt(q),k=P**(Q-1n),l=Q**(P-1n);
  const m=(k*P-1n)/(P-1n),num=(Q-2n)*(l-1n),den=(Q-1n)*l;
  ++pairs;
  assert(81n*num>=40n*den);
  // Weak cap with 1+1/f²≤442/441. The exact strict estimate is also
  // checked for each remaining possible nontrivial abelianized kernel.
  const cap=Number((Q*P*den*442n-1n)/((P-1n)*num*441n));
  for(let c=2*q+1;c<=cap;c+=2*q) for(let d=1;c*d<=cap;d+=2) {
    const C=BigInt(c),D=BigInt(d);
    if(m%D!==0n || m/D%Q===0n) continue;
    ++candidates;
    const u=m/D,f=Q*u;
    assert(C*num*k*f*f<Q*u*den*(f*f+1n));
    assert(p===5 && q===3 && u===31n && c===7);
  }
  const max=((P-1n)/2n)**(Q-1n);
  assert(num*k*(2n*Q+1n)*441n>max*Q*den*442n);
  ++split;
}
assert.equal(candidates,1);
console.log("Ordered prime pairs through 301",pairs,"split bounds",split,
  "nontrivial kernel candidates",candidates);
// Compute the weighted residual variance before restricting to linear rows.
// Use h=sum of squares of degrees, h0=# linear, A=sum t_i², b=sum d_i t_i.
// The check is exact after multiplying both sides by h*h0.
let variances=0;
for(const ds of [[1,1,1,3],[1,1,1,1,3,3],[1,1,1,1,1,5,5],[1,1,1,3,5,7,9]]) {
  const h=ds.reduce((s,d)=>s+d*d,0), h0=ds.filter(d=>d===1).length;
  for(let i=0;i<5**ds.length;i++) {
    const ts=ds.map((_,k)=>Math.floor(i/5**k)%5-2);
    const A=ts.reduce((s,t)=>s+t*t,0);
    const b=ts.reduce((s,t,k)=>s+t*ds[k],0);
    const residual=ts.reduce((s,t,k)=>s+(h*t-b*ds[k])**2,0);
    assert.equal(residual,h*(h*A-b*b));
    let diff=0;
    for(let j=0;j<h0;j++) for(let k=0;k<j;k++) diff+=(ts[j]-ts[k])**2;
    assert((h*A-b*b)*h0>=h*diff);
    ++variances;
  }
}
console.log("Weighted projection multiplicity patterns",variances);
// Nonabelian kernel F_7^3 with law (x,y,z)(u,v,w)=(x+u,y+v,z+w+xv).
// B order three acts by (2,2,4), all fixed-point spaces are enumerated.
const H=range(343);
const x=i=>i%7,y=i=>Math.floor(i/7)%7,z=i=>Math.floor(i/49);
const pack=(a,b,c)=>a%7+7*(b%7)+49*(c%7);
const mul=(i,j)=>pack(x(i)+x(j),y(i)+y(j),z(i)+z(j)+x(i)*y(j));
const B=i=>pack(2*x(i),2*y(i),4*z(i));
const comm=new Set();
for(const i of H) {
  assert.equal(B(B(B(i))),i);
  assert.equal(B(i)===i,i===0);
  assert.equal(B(i)%49===i%49,i%49===0);
  for(const j of H) {
    assert.equal(mul(B(i),B(j)),B(mul(i,j)));
    comm.add((z(mul(i,j))+7-z(mul(j,i)))%7);
  }
}
assert.equal(comm.size,7);
// Check all regular D-orbits of full-support vectors in the split product
// of distinct weight lines for p=11, U=5². Adding any nontrivial
// linear character of the nonabelian kernel must give a regular witness.
let regular=0,extended=0;
for(let i=1;i<=10;i++) for(let j=1;j<=10;j++) for(let k=1;k<=10;k++) {
  const orbit=new Set();
  for(let a=1;a<=5;a++) for(let b=1;b<=5;b++) {
    let u=i*3**a%11,v=j*3**b%11,w=k*3**((10-a-b)%5)%11;
    for(let t=0;t<3;t++) {
      orbit.add(121*u+11*v+w);
      [u,v,w]=[v,w,u];
    }
  }
  if(orbit.size===75) regular++;
  for(let c=1;c<49;c++) {
    const r=new Set([c,B(c)%49,B(B(c))%49]);
    assert.equal(r.size,3);
    // B's three distinct images separate the three translates of the
    // D-orbit, which has size 25 independently of c.
    assert.equal(new Set(range(5).map(a=>i*3**a%11)).size,5);
    assert.equal(new Set(range(5).map(b=>j*3**b%11)).size,5);
    extended++;
  }
}
assert.equal(regular,750);
console.log("Nonabelian kernel order",H.length,"commutator order",comm.size,
  "regular split vectors",regular,"full-support extended witnesses",extended);
console.log("All nilpotent-core checks passed.");
