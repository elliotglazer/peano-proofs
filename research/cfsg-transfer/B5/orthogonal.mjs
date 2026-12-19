// Direct checks of the exterior operators, quadratic action and generating pairs.
// The quadratic space calculation uses vectors, not library group operations.
import assert from "node:assert/strict";
import {matrices} from "./matrices.mjs";
const range=n=>Array.from({length:n},(_,i)=>i);
let signTests=0,elementaryTests=0,extractions=0,cycleTests=0;

// Exterior calculation, independent of the later quadratic model.
for(const p of [2,3])for(const r of [3,4]){
  const n=1<<r,{add,times,one,mul,prod,inverse}=matrices(n,p);
  const plus=(A,B)=>A.map((t,i)=>add(t,B[i]));
  const neg=A=>A.map(t=>(p-t)%p);
  const act=(A,B)=>prod(A,B,inverse(A));
  const parity=x=>x.toString(2).split("1").length%2===1?1:p-1;
  const P=one.map((x,i)=>x?parity(Math.floor(i/n)):0);
  const labels=range(r).flatMap(i=>[i+1,-i-1]);
  const c={};
  for(const i of labels){
    const bit=1<<(Math.abs(i)-1),A=new Uint8Array(n*n);
    for(let m=0;m<n;m++)if(Boolean(m&bit)===(i<0))A[(m^bit)*n+m]=parity(m&(bit-1));
    c[i]=A;
  }
  const R=plus(c[r],neg(c[-r]));
  for(let i=0;i<n;i++)assert.equal(R[(i^(n>>1))*n+i],parity(i));
  for(const i of labels){
    assert.deepEqual(act(R,c[i]),neg(c[Math.abs(i)===r?-i:i]));
    const A=plus(one,mul(c[i],P));
    assert.deepEqual(act(A,P),plus(P,plus(c[i],c[i])));
    assert.deepEqual(act(A,c[-i]),plus(c[-i],neg(plus(P,c[i]))));
    for(const j of labels)if(Math.abs(i)!==Math.abs(j)){
      const G=plus(one,mul(c[i],c[-j]));
      for(const l of labels){
        const expected=l===j?plus(c[j],c[i]):l===-i?plus(c[-i],neg(c[-j])):c[l];
        assert.deepEqual(act(G,c[l]),expected);signTests++;
      }
    }
  }
}

// Choose a primitive monic polynomial by scanning all possible reductions
// of X^d. A single cycle of X on the nonzero coefficients proves the field law.
function field(p,d){
  const size=p**d, all=range(size);
  const digits=a=>range(d).map(i=>Math.floor(a/p**i)%p);
  const pack=a=>a.reduceRight((v,b)=>v*p+b,0);
  const D=all.map(digits);
  const add=(x,y)=>pack(D[x].map((a,i)=>(a+D[y][i])%p));
  const neg=x=>pack(D[x].map(a=>(p-a)%p));
  let powers,log;
  for(const b of all){
    let x=1;powers=[];log=new Int32Array(size).fill(-1);
    while(x&&log[x]===-1){
      log[x]=powers.length;powers.push(x);
      x=pack(D[x].map((_,i)=>((i?D[x][i-1]:0)+D[b][i]*D[x][d-1])%p));
    }
    if(powers.length===size-1&&x===1)break;
  }
  assert.equal(powers.length,size-1);
  const exp=i=>powers[(i%(size-1)+size-1)%(size-1)];
  const mul=(a,b)=>a&&b?exp(log[a]+log[b]):0;
  const pow=(a,j)=>a?exp(log[a]*j):0;
  const inv=a=>{assert(a);return exp(-log[a]);};
  return {add,neg,exp,mul,pow,inv,all,digits};
}

function run(type,r,p,f=1){
  const q=p**f,split=type==="D",rad=type==="B"&&p===2,line=type==="B"&&!rad;
  const d=split?3:(line?1:2),m=split?r-3:(rad||type==="twist")?r-1:r;
  const {add,neg,mul,inv,exp,pow,all,digits}=field(p,d*f);
  const k=all.filter(a=>pow(a,q)===a);
  assert.equal(k.length,q);
  const W=2*m,N=W+(split||rad?2:1),Z=W+1;
  const slot=i=>Math.abs(i)-1+(i<0?m:0);
  const zero=()=>range(N).map(()=>0);
  const unit=j=>{const v=zero();v[j]=1;return v;};
  const scale=(a,x)=>x.map(t=>mul(a,t));
  const plus=(x,y)=>x.map((t,i)=>add(t,y[i]));
  const e=i=>unit(slot(i));
  const u=unit(W),v=unit(Z);
  const trace=x=>add(x,add(pow(x,q),pow(x,q*q)));
  const Q=x=>{
    let y=split?trace(mul(x[W],x[Z])):pow(x[W],line?2:q+1);
    if(rad)y=add(y,pow(x[Z],2));
    for(let i=0;i<m;i++)y=add(y,mul(x[i],x[m+i]));
    return y;
  };
  const B=(x,y)=>add(Q(plus(x,y)),neg(add(Q(x),Q(y))));
  const basis=range(W).map(unit);
  for(let i=0;i<d*f;i++){
    basis.push(scale(p**i,u));if(split)basis.push(scale(p**i,v));
  }
  if(rad)basis.push(v);
  const compose=(...a)=>x=>a.reduceRight((v,b)=>b(v),x);
  const agree=(A,B)=>{for(const x of basis)assert.deepEqual(A(x),B(x));};
  const I=x=>x;
  const isometry=A=>{
    const b=basis.map(A);
    for(let i=0;i<b.length;i++)for(let j=0;j<=i;j++)assert.equal(Q(plus(b[i],b[j])),Q(plus(basis[i],basis[j])));
  };
  const T=(i,b)=>x=>{
    const z=x[slot(-i)];
    const y=plus(x,scale(z,b)),j=slot(i);
    y[j]=add(y[j],neg(add(B(b,x),mul(z,Q(b)))));
    return y;
  };
  const X=(i,j,b)=>x=>{
    const y=x.slice();
    y[slot(i)]=add(y[slot(i)],mul(b,x[slot(j)]));
    y[slot(-j)]=add(y[slot(-j)],neg(mul(b,x[slot(-i)])));
    return y;
  };
  const D=(i,a)=>x=>{
    const y=x.slice();
    y[slot(i)]=mul(a,x[slot(i)]);y[slot(-i)]=mul(inv(a),x[slot(-i)]);
    return y;
  };
  const n=(i,b)=>compose(T(i,b),T(-i,scale(inv(Q(b)),b)),T(i,b));
  const test=split?plus(u,v):u;
  assert(Q(test)||split&&p===3);
  if(m>1){
    const b=rad?plus(u,v):u,c=split?v:scale(exp(1),u);
    const left=compose(X(1,2,1),T(2,b),X(1,2,neg(1)));
    agree(left,compose(T(1,b),T(2,b),X(1,-2,Q(b))));
    const bracket=compose(T(1,scale(neg(1),b)),T(2,scale(neg(1),c)),T(1,b),T(2,c));
    agree(bracket,X(1,-2,neg(B(b,c))));elementaryTests+=2;
  }
  if(!split){
    const b=scale(exp(1),u),A=n(1,b);
    isometry(A);agree(compose(A,A),I);
    assert.deepEqual(A(e(1)),scale(neg(inv(Q(b))),e(-1)));
    assert.deepEqual(A(e(-1)),scale(neg(Q(b)),e(1)));
    elementaryTests+=2;
  }
  const signedCycle=x=>{
    const y=x.slice();
    for(let i=0;i<m;i++){
      const j=(i+1)%m,s=j===0&&m%2===0?neg(1):1;
      y[j]=mul(s,x[i]);y[m+j]=mul(s,x[m+i]);
    }
    return y;
  };
  const cycleInv=x=>{
    const y=x.slice();
    for(let i=0;i<m;i++){
      const j=(i+1)%m,s=j===0&&m%2===0?neg(1):1;
      y[i]=mul(s,x[j]);y[m+i]=mul(s,x[m+j]);
    }
    return y;
  };
  const swap=x=>{const y=x.slice();[y[W],y[Z]]=[x[Z],x[W]];[y[0],y[m]]=[x[m],x[0]];return y;};
  const flip=split?swap:n(1,u),w=compose(flip,signedCycle),wi=compose(cycleInv,flip);
  let h,hi,i=1,start=u;
  if(split){
    start=plus(u,v);
    const scalar=exp(q-1);
    const rot=a=>x=>{const y=x.slice();y[W]=mul(x[W],a);y[Z]=mul(x[Z],inv(a));return y;};
    h=rot(scalar);hi=rot(inv(scalar));
  }else if(line){
    i=2;
    h=compose(D(1,exp(1)),D(2,exp(-1)));hi=compose(D(1,exp(-1)),D(2,exp(1)));
  }else{
    const a=rad?exp(q-1):exp(1),b=scale(a,u),j=rad?1:2;
    if(rad)start=plus(u,v);
    h=compose(n(j,b),n(j,u));hi=compose(n(j,u),n(j,b));
  }
  const g=compose(T(i,start),w),gi=compose(wi,T(i,scale(neg(1),start)));
  for(const [A,invA] of [[h,hi],[w,wi],[g,gi]]){
    isometry(A);agree(compose(A,invA),I);
  }
  const z=compose(g,h,gi),zi=compose(g,hi,gi);
  const extract=compose(h,z,hi,zi),t=extract(e(-i));
  const a=zero();a[W]=t[W];if(split)a[Z]=t[Z];
  agree(extract,T(i,a));
  // The prime-field dimension of the orbit is checked by row reduction.
  const rows=[];
  let y=a;
  const degree=(split?2:1)*d*f;
  for(let j=0;j<degree;j++){
    const row=y.slice(W,W+(split?2:1)).flatMap(digits);
    for(const [j,b] of rows){
      const s=row[j];
      for(let l=0;l<row.length;l++)row[l]=(row[l]-s*b[l]+p*p)%p;
    }
    const pivot=row.findIndex(x=>x);
    assert(pivot>=0);
    const r=range(p).find(t=>t*row[pivot]%p===1);
    rows.push([pivot,row.map(t=>t*r%p)]);
    y=scale(h(e(i))[slot(i)],h(y));
  }
  extractions++;
  if(rad){
    const g0=compose(T(1,v),w),g0i=compose(wi,T(1,v));
    for(let j=1;j<m;j++)agree(compose(g0,T(j,u),g0i),compose(w,T(j,u),wi));
    for(const j of [1,...range(m-1).map(i=>i-m)])agree(compose(g0i,T(j,u),g0),compose(wi,T(j,u),w));
    for(const a of k)if(a)agree(compose(n(1,scale(a,u)),n(1,u)),D(1,mul(a,a)));
    cycleTests+=2*m-1;
  }
}
for(const p of [2,3,5,7]){
  for(const r of [4,5,7]){run("D",r,p);run("twist",r,p);}
  for(const r of [3,4,5])run("B",r,p);
  if(p>=5)run("B",2,p);
}
for(const r of [2,3,5])run("B",r,2,2);
for(const r of [4,6]){run("D",r,2,2);run("twist",r,2,2);}
console.log("Exterior and quadratic tests",{signTests,elementaryTests,extractions,cycleTests});
