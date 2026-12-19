// Exact checks accompanying paired-field.md. Run with Node.js.
import { strict as assert } from "node:assert";

const mod=(x,n)=>((x%n)+n)%n;
const range=n=>Array.from({length:n},(_,i)=>i);
const primes=range(102).filter(n=>n>1 && !range(n-2).some(j=>n%(j+2)===0));
const powMod=(a,b,m)=>{
  let r=1;
  while(b>0) { if(b%2===1) r=(r*a)%m; b=Math.floor(b/2); a=a*a%m; }
  return r;
};

// Check the two-orientation comparison with q<p, including the
// exceptional small pairs p=5, q=3 and p=7, q=3.
let primePairs=0;
for(const p of primes) for(const q of primes) if(2<q && q<p) {
  const P=BigInt(p),Q=BigInt(q), m=(P**Q-1n)/(P-1n);
  const z=Q**(P-1n), num=(Q-2n)*(z-1n), den=(Q-1n)*z;
  assert(num*81n>=40n*den);
  if(q>=5) {
    assert(num*3n>2n*den);
    assert(Q*den*((P-1n)/2n)**(Q-1n)<num*P**(Q-1n));
  }
  const l=Q*m*den, r=num*P**(Q-1n);
  assert(l<2n*P*r && l<3n*Q*r);
  for(let c=1;c<3*q;c+=2*q) for(let d=1;d*c<3*q;d+=2) {
    if(BigInt(c*d)*r<l && mod(c-d,p)===0) assert(c===1 && d===1);
  }
  ++primePairs;
}
console.log("Ordered prime pairs through p=101:",primePairs);

// Laurent coefficient checks in Z[X,X^-1] for the additive Q-module.
// Every polynomial recorded here acts on the same y.
function lp(terms) {
  const out=new Map();
  for(const [e,v] of terms) out.set(e,(out.get(e)??0)+v);
  return [...out].filter(([,v])=>v!==0).sort(([i],[j])=>i-j);
}
const shift=(a,k,w=1)=>a.map(([e,v])=>[e+k,w*v]);
const add=(...args)=>lp(args.flat());
const S=k=>[[],k], T=k=>[lp([[k,1],[0,-1]]),k];
function Y(...words) {
  return words.reduce(([v,i],[w,j])=>[add(v,shift(w,i)),i+j],[[],0]);
}
const eq=(a,b)=>assert.deepEqual(a,b);
eq(Y(S(3),T(-2),S(-1)),Y(T(1),S(2),T(-3)));
eq(S(2),Y(T(3),S(-1),T(-2),S(3),T(-1)));
eq(Y(S(-1),T(2),S(-1)),Y(T(1),S(-2),T(1)));
let comparisons=0;
for(let a=-29;a<=29;a++) for(let c=-29;c<=29;c++) {
  const b=-a-c;
  const [v,i]=Y(T(1),S(-b),T(1)), [w,j]=Y(S(c),T(2),S(a));
  assert.equal(i,j);
  const L=lp([[0,1],[1+a+c,1],[c,-1],[c+1,-1]]);
  eq(add(v,shift(w,0,-1)),add(shift(L,1),shift(L,0,-1)));
  assert.equal(L.reduce((s,[,v])=>s+v,0),0);
  const [v1,i1]=Y(S(a),T(-a-1)), [v2,i2]=Y(T(-c-1),S(c));
  assert.equal(i1,i2);
  eq(add(v1,shift(v2,0,-1)),lp(shift(L,-c-1,-1)));
  comparisons++;
}
console.log("Exact Laurent comparison identities:",comparisons);

// Free group words with exponents linear in a formal variable p.
const word=(name,a=1,b=0)=>[[name,a,b]];
function mult(...args) {
  const ans=[];
  for(const [x,a,b] of args.flat()) {
    if(a===0 && b===0) continue;
    if(ans.length && ans.at(-1)[0]===x) {
      const [,c,d]=ans.pop();
      if(a+c!==0 || b+d!==0) ans.push([x,a+c,b+d]);
    } else ans.push([x,a,b]);
  }
  return ans;
}
const inv=w=>[...w].reverse().map(([x,a,b])=>[x,a===0?0:-a,b===0?0:-b]);
const t=k=>word("t",k),u=i=>word("u"+i),v=i=>word("v"+i),r=i=>word("r"+i);
const K=i=>mult(u(i),r(i),v(i));
const r2=mult(inv(u(2)),t(1),inv(K(1)),t(-2),inv(K(3)),t(1),inv(v(2)));
const w1=mult(t(1),v(2),t(-1),u(3));
const w2=mult(v(3),t(2),u(1),t(-2));
const w3=mult(v(1),t(-1),u(2),t(1));
eq(mult(t(1),inv(r2),t(1)),mult(w1,r(3),w2,t(2),r(1),w3));
const W=(i,a,b=0)=>word("w"+i,a,b);
const original=mult(W(1,1),r(3),W(2,1),t(2),r(1),W(3,1));
const powered=mult(W(1,0,1),r(3),W(2,0,1),t(2),r(1),W(3,0,1));
const surround=X=>mult(W(2,0,-1),inv(r(3)),W(1,0,-1),X,W(3,-1),inv(r(1)),t(-2));
eq(surround(original),mult(W(2,0,-1),inv(r(3)),W(1,1,-1),r(3),W(2,1)));
eq(surround(powered),mult(t(2),r(1),W(3,-1,1),inv(r(1)),t(-2)));
console.log("Free-word cancellation with formal p passed.");

// Construct polynomial-basis fields independently. The degree q is
// prime. A monic degree-q divisor of X^(p^q)-X with no linear factor
// is irreducible. Multiplicative tables are checked by a full orbit.
function field(p,q) {
  const M=p**q,m=(M-1)/(p-1);
  assert(Number.isSafeInteger(M*M));
  const digits=n=>range(q).map(i=>Math.floor(n/(p**i))%p);
  const toInt=a=>a.reduceRight((z,c)=>z*p+mod(c,p),0);
  const minus=(x,y)=>{
    let z=0, f=1;
    for(let i=0;i<q;i++) {
      z+=f*mod((x%p)-(y%p),p); f*=p;
      x=Math.floor(x/p);y=Math.floor(y/p);
    }
    return z;
  };
  const evaluate=(f,x)=>f.reduceRight((v,b)=>(v*x+b)%p,1);
  let f;
  function product(x,y) {
    const z=Array(2*q-1).fill(0),a=digits(x),b=digits(y);
    for(let i=0;i<q;i++) for(let j=0;j<q;j++) z[i+j]+=a[i]*b[j];
    for(let i=2*q-2;i>=q;i--) for(let j=0;j<q;j++) z[i-q+j]-=mod(z[i],p)*f[j];
    return toInt(z.slice(0,q));
  }
  function power(x,n) {
    let z=1;
    while(n>0) {
      if(n%2===1) z=product(z,x);
      x=product(x,x); n=Math.floor(n/2);
    }
    return z;
  }
  let found=false;
  for(let i=1;i<M;i++) {
    f=digits(i);
    if(f[0]===0 || range(p).some(x=>evaluate(f,x)===0)) continue;
    if(power(p,M)===p) {found=true;break;}
  }
  assert(found);
  const factors=[];
  let b=M-1;
  for(let i=2;i<=b;i++) if(b%i===0) {
    factors.push(i);
    while(b%i===0)b/=i;
  }
  let g=p;
  while(g<M && factors.some(r=>power(g,(M-1)/r)===1)) g++;
  assert(g<M);
  const exp=new Int32Array(M-1),log=new Int32Array(M).fill(-1);
  for(let i=0,x=1;i<M-1;i++,x=product(x,g)) {
    assert.equal(log[x],-1);
    exp[i]=x; log[x]=i;
  }
  const mul=(x,y)=>x*y===0?0:exp[(log[x]+log[y])%(M-1)];
  for(let i=1;i<200;i++) {
    const x=(i*113)%M,y=(73*i+19)%M;
    assert.equal(mul(x,y),product(x,y));
  }
  const pow=(x,k)=>x===0?0:exp[mod(log[x]*k,M-1)];
  const D=range(m).map(i=>exp[i*(p-1)]);
  const inD=x=>x!==0 && log[x]%(p-1)===0;
  assert.equal(D.filter(x=>x<p).length,1);
  const X=D.filter(a=>inD(minus(2,a)));
  assert(X.length>1);
  const M0=BigInt(M),m0=BigInt(m), delta=BigInt(X.length)*M0-m0*m0;
  assert(delta*delta<=M0*M0*(M0-m0));
  if(q>=5) assert((m0*m0-M0)**2n>M0*M0*(M0-m0));
  // The cubic construction checked by testing each value and each root.
  if(q===3) {
    const good=range(p).filter(k=>range(p).every(x=>mod((x-1)**3+k*x*(x-2),p)!==0));
    assert(good.length>=2);
    for(const k of good) {
      const roots=range(M).filter(x=>
        minus(pow(minus(x,1),3),mul(mod(-k,p),mul(x,minus(x,2))))===0);
      assert.equal(roots.length,3);
      for(const a of roots) assert(a>=p && inD(a) && inD(minus(2,a)));
    }
  }
  // Check both moments over the entire affine plane in the smallest case.
  if(M<=125) {
    let first=0,second=0;
    for(let u0=0;u0<M;u0++) for(let v0=0;v0<M;v0++) {
      const count=D.filter(x=>inD(minus(mul(u0,x),minus(0,v0)))).length;
      first+=count;second+=count*count;
    }
    assert.equal(first,M*m*m);
    assert.equal(second,M*m*m+m**3*(m-1));
  }
  // Test the three normal forms against every possible t-action with
  // sigma^p = 1 on the cyclic D. The group comparison is impossible,
  // so expect an explicit failure of shifted inversion for each action.
  const autos=range(m).filter(k=>powMod(k,p,m)===1);
  let baseInv=0;
  while(((p-1)*baseInv)%m!==1) baseInv++;
  function normal(i,x,k) {
    const transl=minus(i,mul(k,pow(x,-1)));
    assert(transl!==0);
    const left=D[mod(-log[transl]*baseInv,m)];
    const right=mul(x,pow(left,-1)), c=mul(transl,left);
    assert(c>0 && c<p && inD(left) && inD(right));
    assert.equal(mul(left,right),x);
    assert.equal(minus(mul(i,left),mul(k,pow(right,-1))),c);
    return [left,c,right];
  }
  let failures=0;
  for(const k of autos) {
    const k2=k*k%m, k3=k2*k%m;
    let bad=0;
    for(const a of X) {
      const b0=minus(2,a);
      const A=pow(a,-k3);
      if(!inD(minus(2,A))) bad++;
      const triples=[[1,A,2],[3,pow(mul(a,pow(b0,-1)),k2),1],[2,pow(b0,k),3]];
      for(const [i,x,j] of triples) {
        const [left,c,right]=normal(i,x,j);
        eq(normal(i,pow(x,p),j),[pow(left,p),c,pow(right,p)]);
        if(i===1) assert.equal(c===p-1,inD(minus(2,A)));
      }
    }
    assert(bad>0);
    failures+=bad;
  }
  console.log("Finite field",{p,q,m,doubleNorm:X.length,actions:autos.length,failures});
}
for(const [p,q] of [[5,3],[11,3],[17,3],[23,3],[7,5],[13,5],[17,5]]) field(p,q);
console.log("Paired-field calculations passed. The structural and character inputs are assumptions.");
