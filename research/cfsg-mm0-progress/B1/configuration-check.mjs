// Exact integer tests for the configuration, fixed-row and packet arguments.
// Run with Node.js. Local groups here are not hypothetical simple groups.
import {strict as assert} from 'node:assert';
const range=n=>Array.from({length:n},(_,i)=>i);
const mod=(i,n)=>((i%n)+n)%n;
const primes=range(152).filter(n=>n>=3 && !range(n-2).some(i=>n%(i+2)===0));
let orders=0,critical=0,quad=0,layers=0;
for(const q of primes) for(let n=3;n<=401;n+=2) if(n%q) {
  ++orders;
  // The row projection loses at most 9/(50q), while the remaining
  // density after telescoping exceeds 5/(12q).
  assert(50*q*n<9*(1+(q-1)*(2*n-1)**2));
  assert(12*(3*n-4)>=20*n);
  if((q*q-1)%n===0) {
    ++quad;
    assert(q**4>4*n*n);
    if(q*q<=4*n*n) {
      ++critical;
      assert((q-1)%n!==0);
      assert((q*q-1)/n>=2 && (q*q-1)%(2*n)===0);
    }
  }
}
// Irreducible scalar weights and exterior-square weights modulo
// 1+r+...+r^(q-1), with r a distinct odd prime.
for(const r of primes) for(const q of primes.filter(q=>q<=43 && q!==r)) {
  const R=BigInt(r),Q=BigInt(q),m=(R**Q-1n)/(R-1n);
  const w=range(q).map(i=>R**BigInt(i));
  const set=new Set(w);
  for(let i=0;i<q;i++) for(let j=0;j<i;j++) {
    const s=w[i]+w[j];
    assert(s<m && !set.has(s));
    ++layers;
  }
}
console.log("Coprime q,n pairs",orders,"quadratic cases",quad,
            "small abelianizations",critical,"exterior weight pairs",layers);

// Exhaustive small row coefficients, including a composite outer order.
let norms=0,linear=0,saturations=0;
for(const [q,n] of [[3,5],[5,3],[5,9],[7,3]]) {
  for(const k of [-4,-2,2,4]) for(let r=-2;r<=2;r++) {
    const D=1+n*k;
    for(let mask=0;mask<5**(n-1);mask++) {
      let extra=0,sum=0;
      for(let j=0,u=mask;j<n-1;j++,u=Math.floor(u/5)) {
        const s=u%5-2;
        sum+=s;
        extra+=s*s+(q-1)*(r+s+k)**2;
      }
      const total=n*k*k-2*r;
      const grid=k*k+(q-1)*r*r+extra;
      assert(n*(total-grid)<D*D-1);
      if(sum===-(n-1)*k && grid<=total) {
        assert.equal(r,0);
        assert.equal(total,grid);
        ++saturations;
      }
      ++norms;
    }
  }
  for(let u=-2;u<=2;u++) for(let mask=0;mask<5**(n-1);mask++) {
    let cost=1+(q-1)*u*u;
    let allNeg=true;
    for(let j=0,x=mask;j<n-1;j++,x=Math.floor(x/5)) {
      const s=x%5-2;
      cost+=s*s+(q-1)*(u+s+1)**2;
      if(s!==-1) allNeg=false;
    }
    if(cost<=n) assert(u===-1 || (u===0 && allNeg && cost===n));
    ++linear;
  }
}
console.log("Correction norms",norms,"linear arrays",linear,"saturations",saturations);

// Check both orientation changes and the divisibility step n|t.
let orientations=0;
for(let m=2;m<=50;m+=2) for(let n=3;n<=99;n+=2) {
  for(let t=-n;t<=n;t++) {
    if(1+m*t*t<=n+2*t && t%n===0) assert.equal(t,0);
    if((t-1)**2+(m-1)*t*t<2) {
      assert(t===0 || (m===2 && t===1));
      if(t===1) assert.equal(1-t,0);
    }
    ++orientations;
  }
}
console.log("Orientation and congruence checks",orientations);

// Local groups Q : A, with Q the exponent-q Heisenberg group of order q^3.
// Use the alternating cocycle (x v-y u)/2. The generator of A is diagonal
// when n | q-1, and has irreducible quadratic polynomial when n | q+1.
// A signed fixed irreducible is recovered using the conjugacy classes,
// then checked by every class-sum multiplication identity in Z[zeta_q].
for(const [q,n] of [[5,3],[7,3],[11,3],[17,9],[19,9]]) {
  const e=(q-1)%n===0?1:-1;
  assert.equal((q-e)%n,0);
  const ident=[1,0,0,1],half=(q+1)/2;
  const mm=([a,b,c,d],[w,x,y,z])=>[
    (a*w+b*y)%q,(a*x+b*z)%q,(c*w+d*y)%q,(c*x+d*z)%q
  ];
  const same=(u,v)=>u.every((x,i)=>x===v[i]);
  const vec=(m,x,y)=>[(m[0]*x+m[1]*y)%q,(m[2]*x+m[3]*y)%q];
  const inv=k=>range(q).find(i=>mod(i*k,q)===1);
  let ms;
  for(let t=1;t<q;t++) {
    const v=e===1?[t,0,0,inv(t)]:[0,q-1,1,t];
    const powers=[ident];
    for(let i=1;i<=n;i++) powers.push(mm(powers.at(-1),v));
    if(same(powers[n],ident)&&!powers.slice(1,n).some(m=>same(m,ident))) {
      ms=powers.slice(0,n);break;
    }
  }
  assert(ms);
  const q2=q*q,q3=q2*q,N=n*q3;
  const pack=(x,y,z,i)=>x+q*(y+q*(z+q*i));
  const arr=range(N);
  const X=arr.map(g=>g%q),Y=arr.map(g=>Math.floor(g/q)%q);
  const Z=arr.map(g=>Math.floor(g/q2)%q),A=arr.map(g=>Math.floor(g/q3));
  function mul(g,h) {
    const m=ms[A[g]],x=X[g],y=Y[g];
    const u=(m[0]*X[h]+m[1]*Y[h])%q,v=(m[2]*X[h]+m[3]*Y[h])%q;
    return pack((x+u)%q,(y+v)%q,mod(Z[g]+Z[h]+half*(x*v-y*u),q),(A[g]+A[h])%n);
  }
  const inverse=g=>{
    const k=mod(-A[g],n),[x,y]=vec(ms[k],mod(-X[g],q),mod(-Y[g],q));
    return pack(x,y,mod(-Z[g],q),k);
  };
  const gens=[1,q,q2,q3];
  const conj=gens.map(t=>{
    const ti=inverse(t);
    return arr.map(g=>mul(mul(ti,g),t));
  });
  const cls=new Int32Array(N).fill(-1),classes=[];
  for(const g of arr) {
    assert.equal(mul(g,inverse(g)),0);
    if(cls[g]!==-1) continue;
    const todo=[g],id=classes.length;
    classes.push(todo);
    cls[g]=id;
    for(let i=0;i<todo.length;i++) for(const c of conj) {
      const y=c[todo[i]];
      if(cls[y]===-1) {cls[y]=id;todo.push(y);}
      else assert.equal(cls[y],id);
    }
  }
  assert.equal(classes.length,q*n+(q*q-1)/n);
  // Signed trace D*zeta^z at B, zeta^z at (B,A^#), zero elsewhere.
  const coeff=new Int32Array(N),phase=new Int32Array(N),D=e*q;
  assert.equal(mod(D-1,2*n),0);
  for(let i=0;i<n;i++) for(let z=0;z<q;z++) {
    const c=classes[cls[pack(0,0,z,i)]];
    assert.equal(c.length,i?q2:1);
    for(const g of c) {
      assert.equal(coeff[g],0);
      coeff[g]=i?1:D;phase[g]=z;
    }
  }
  assert.equal(coeff.reduce((v,c)=>v+c*c,0),N);
  let products=0;
  for(const K of classes) for(const L of classes) {
    const k=K[0],l=L[0],v=new Int32Array(q);
    for(const h of K) {
      const t=mul(l,h);
      v[phase[t]]+=D*coeff[t];
    }
    v[(phase[k]+phase[l])%q]-=K.length*coeff[k]*coeff[l];
    // The only rational relation on 1,zeta,...,zeta^(q-1) is the full sum.
    assert(v.every(x=>x===v[0]));
    products+=K.length;
  }
  // W=BA. The local A^# B support returns to W only from W.
  const W=arr.filter(g=>X[g]===0 && Y[g]===0);
  const sizes=new Map();
  for(const w of W) if(A[w]) sizes.set(cls[w],(sizes.get(cls[w])||0)+1);
  assert.equal(sizes.size,(n-1)*q);
  for(const [i,t] of sizes) assert(t===1 && classes[i].length===q2);
  // On Q the signed fixed rows have exactly the asserted Gram and
  // principal coefficients after subtracting their signed degree.
  for(let i=1;i<q;i++) for(let j=1;j<q;j++) {
    const c=new Int32Array(q);
    c[0]+=D*D*q3;
    for(let z=0;z<q;z++) {
      c[mod((i-j)*z,q)]+=D*D;
      c[i*z%q]-=D*D;
      c[mod(-j*z,q)]-=D*D;
    }
    c[0]-=q3*(D*D+(i===j?1:0));
    assert(c.every(x=>x===c[0]));
  }
  console.log("Heisenberg q",q,"n",n,"D",D,"order",N,"classes",classes.length,
              "class products",products);
}

// The noncentral fixed-subgroup case. In UT_4(7) use diagonal weights
// (0,1,0,2) modulo 3. B consists of the 13-coordinate alone, while
// Z(Q) is the 14-coordinate with free action. Test by multiplication
// with all elementary generators, including the quotient to UT_3(7).
{
  const q=7,powers=[1,2,4],w=[0,1,0,2];
  const roots=[[0,1],[1,2],[2,3],[0,2],[1,3],[0,3]];
  const weights=roots.map(([i,j])=>powers[mod(w[i]-w[j],3)]);
  const act=x=>x.map((t,i)=>t*weights[i]%q);
  const mul=([a,b,c,d,e,f],[u,v,t,w,x,y])=>[
    (a+u)%q,(b+v)%q,(c+t)%q,(d+w+a*v)%q,(e+x+b*t)%q,(f+y+a*x+d*t)%q];
  const gens=range(6).map(i=>range(6).map(j=>i===j?1:0));
  const eq=(x,y)=>x.every((a,i)=>a===y[i]);
  let B=0,Z=0,BC=0;
  for(let g=0;g<q**6;g++) {
    const x=range(6).map(i=>Math.floor(g/q**i)%q);
    const y=act(x),fixed=eq(x,y);
    assert(eq(act(act(y)),x));
    let central=true;
    for(const z of gens) {
      assert(eq(act(mul(x,z)),mul(y,act(z))));
      if(!eq(mul(x,z),mul(z,x))) central=false;
    }
    if(central) Z++;
    if(fixed) B++;
    if(central&&fixed) BC++;
  }
  assert(B===q && Z===q && BC===1);
  assert(!eq(mul(gens[0],gens[1]),mul(gens[1],gens[0])));
  assert(!eq(mul(gens[3],gens[2]),mul(gens[2],gens[3])));
  console.log("Noncentral fixed case order",q**6,"fixed",B,"center",Z,"intersection",BC);
}

// Active lower r-central layers. Let H=(Z/121)^3 semidirect T, with
// T={(t1,t2,t3):sum t=0} acting diagonally by 1+11*t. U consists of
// determinant-one order-5 diagonal units. B acts by cycling coordinates.
// The center and derived group of H are 11P. Test the weights on both
// layers, the power map on every vector and the fixed-line lifts.
{
  const r=11,L=r*r;
  const sum=x=>x.reduce((a,b)=>a+b,0);
  const cycle=([x,y,z])=>[y,z,x];
  const eq=(x,y)=>x.every((a,i)=>a===y[i]);
  const T=range(r*r).map(i=>[i%r,Math.floor(i/r),mod(-i%r-Math.floor(i/r),r)]);
  const units=range(L).filter(a=>a**5%L===1);
  assert.equal(units.length,5);
  const U=units.flatMap(x=>units.map(y=>[x,y,units.find(z=>x*y*z%L===1)]));
  assert(U.every(x=>x.every(t=>t!=null)));
  const weights=range(3).map(i=>U.map(u=>u[i]%r));
  for(let i=0;i<3;i++) for(let j=0;j<3;j++) {
    assert(weights[i].some((t,k)=>t*weights[j][k]%r!==1));
    if(i!==j) assert(!eq(weights[i],weights[j]));
  }
  assert.equal(T.filter(x=>eq(x,cycle(x))).length,1);
  assert.equal(U.filter(x=>eq(x,cycle(x))).length,1);
  let central=0,fixed=0;
  for(let g=0;g<L**3;g++) {
    const v=[g%L,Math.floor(g/L)%L,Math.floor(g/L**2)];
    if(T.every(t=>t.every((a,i)=>v[i]*a%r===0))) central++;
    if(eq(cycle(v),v)) fixed++;
    for(const i of [0,1,2]) assert.equal(r*v[i]%L,r*(v[i]%r));
  }
  assert.equal(central,r**3);
  assert.equal(fixed,L);
  for(const t of T) {
    assert.equal(sum(t)%r,0);
    for(const a of t) {
      let y=0,p=1;
      for(let j=0;j<r;j++) {y=(y+p)%L;p=p*(1+r*a)%L;}
      assert.equal(y,r);assert.equal(p,1);
    }
  }
  console.log("Moving-center example order",r**8,"center",central,
    "cyclic fixed subgroup",fixed,"diagonal automorphisms",U.length);
}
console.log("All configuration checks passed.");
