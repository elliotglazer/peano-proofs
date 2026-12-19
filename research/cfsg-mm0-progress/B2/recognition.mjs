/**
 * Independent tests for the S recognition calculations.
 * Only Node's assertion module is used. Run with node recognition.mjs.
 */
import assert from 'node:assert/strict';

const range = n => Array.from({length:n},(_,i)=>i);
const gcd = (a,b) => b ? gcd(b,a%b) : a;
const key = values => String.fromCharCode(...values);
function powers(order,mul) {
  const all=range(order), nz=all.slice(1);
  function pow(a,b) {
    let out=1;
    while(b) {
      if(b%2) out=mul(out,a);
      a=mul(a,a);
      b=Math.floor(b/2);
    }
    return out;
  }
  const inv=all.map(a=>pow(a,order-2));
  for(const a of nz) assert.equal(mul(a,inv[a]),1);
  const div=(a,b)=>{assert.ok(b); return mul(a,inv[b]);};
  return {all,nz,mul,inv,div,pow};
}
function binary(n) {
  const q=2**n, polynomial=({2:7,3:11,4:19,5:37,6:67,7:131,8:283,9:529})[n];
  assert.ok(polynomial);
  const m=range(q).map(a=>Uint16Array.from(range(q),b=>{
    let u=a,v=b,c=0;
    while(v) {
      if(v&1) c^=u;
      u<<=1; v>>=1;
      if(u&q) u^=polynomial;
    }
    return c;
  }));
  return {q,...powers(q,(a,b)=>m[a][b])};
}
// E is constructed as F[t] / (t^2+t+d), independently of the
// single-polynomial extension used to check the models in verify.mjs.
function quadratic(F) {
  const {q,mul:m,all}=F;
  const d=all.find(a=>all.every(x=>(m(x,x)^x)!==a));
  assert.ok(d);
  const lo=a=>a&(q-1), hi=a=>Math.floor(a/q);
  const mul=(a,b)=>{
    const x=lo(a),y=hi(a),u=lo(b),v=hi(b),yv=m(y,v);
    return (m(x,u)^m(d,yv)) + q*(m(x,v)^m(y,u)^yv);
  };
  const E=powers(q*q,mul), bar=a=>a^hi(a);
  for(const x of E.all)assert.equal(E.pow(x,q),bar(x));
  return {...E,bar,trace:x=>x^bar(x),norm:x=>mul(x,bar(x))};
}
function matrix(n,m) {
  const product=(A,B)=>{
    const C=Array(n*n).fill(0);
    for(let i=0;i<n;i++)for(let j=0;j<n;j++)for(let t=0;t<n;t++)
      C[i*n+j]^=m(A[i*n+t],B[t*n+j]);
    return C;
  };
  const times=(...args)=>args.reduce(product);
  const J=range(n*n).map(i=>+(i%n+Math.floor(i/n)===n-1));
  return {J,times};
}

// Multiply two independently checked decompositions t x t = g(x) h(x) t f(x).
// Retain the old h(v)^(-1) prediction as a deliberate mutant. The middle
// t reverses this factor once more, so the actual right factor is h(v).
function productRegression({name,rows,m,inv,pairT,act,prod,U,times,checkMatrices}) {
  let pairs=0,wrong=0;
  for(const u of rows.values())for(const v of rows.values()) {
    const uv=prod(u.x,v.x);
    if(checkMatrices) assert.equal(key(U(uv)),key(times(U(u.x),U(v.x))));
    const z=prod(u.f,v.g), center=rows.get(key(z)), out=rows.get(key(uv));
    if(!out) {
      assert.ok(uv.every(x=>x===0)&&z.every(x=>x===0));
      continue;
    }
    assert.ok(center);
    const before=m(u.h,center.h);
    assert.equal(out.h,m(before,v.h));
    assert.equal(key(out.f),key(prod(act(center.f,pairT(v.h)),v.f)));
    assert.equal(key(out.g),key(prod(u.g,act(center.g,inv[u.h]))));
    if(out.h!==m(before,inv[v.h]))wrong++;
    pairs++;
  }
  assert.equal(pairs,rows.size*(rows.size-1));
  assert.ok(wrong>0);
  console.log(name+' | product identities='+pairs+' | rejected inverse-factor predictions='+wrong);
}

function linear(n) {
  const {q,nz,mul:m,inv,pow}=binary(n);
  const {J,times}=matrix(2,m);
  const U=([x])=>[1,x,0,1];
  const rows=new Map();
  for(const x of nz) {
    const h=m(x,x), f=[inv[x]];
    const root=pow(h,q/2);
    assert.deepEqual(times(J,U([x]),J),times(U(f),[inv[root],0,0,root],J,U(f)));
    rows.set(key([x]),{x:[x],f,g:f,h});
  }
  if(q===4) {
    // F4 = F2[t]/(t^2+t+1), t encoded by 2.
    const u=rows.get(key([1])),v=rows.get(key([2]));
    const z=rows.get(key([u.f[0]^v.g[0]]));
    assert.equal(rows.get(key([3])).h,2);
    assert.equal(m(m(u.h,z.h),v.h),2);
    assert.equal(m(m(u.h,z.h),inv[v.h]),1);
  }
  productRegression({name:'Linear q='+q,rows,m,inv,pairT:a=>inv[a],act:([x],a)=>[m(x,a)],
    prod:([x],[y])=>[x^y],U,times,checkMatrices:true});
}

function suzuki(n) {
  const {q,all,nz,mul:m,pow,inv,div}=binary(n);
  const th=2**((n+1)/2),rho=th/2,d=th+1;
  const {J,times}=matrix(4,m);
  const U=([x,z])=>[1,x,z,pow(x,th+2)^m(x,z)^pow(z,th),
                     0,1,pow(x,th),pow(x,d)^z,0,0,1,x,0,0,0,1];
  const K=a=>[pow(inv[a],rho+1),0,0,0,0,pow(inv[a],rho),0,0,
              0,0,pow(a,rho),0,0,0,0,pow(a,rho+1)];
  const P=(a,b)=>[a^b,m(a^b,pow(b,th))];
  const sqrtD=[];
  for(const a of all)sqrtD[pow(a,d)]=a;
  const seen=new Set(), rows=new Map();
  const check=(x,g,L,f)=>{
    const left=times(J,U(x),J), right=times(U(g),K(m(L,L)),J,U(f));
    assert.deepEqual(left,right);
    const [a,b]=x, N=U(x)[3];
    assert.ok(N);
    // Independently reverse and renormalize the right-action column.
    assert.deepEqual(f,[div(b,N),div(a,N)]);
    seen.add(key(x));
    rows.set(key(x),{x,g,h:m(L,L),f});
  };
  for(const a of nz)check([0,pow(a,d)],[inv[a],pow(inv[a],d)],a,[inv[a],0]);
  for(const a of all)for(const b of all)if(a!==b) {
    const L=sqrtD[pow(a,d)^pow(b,d)];
    check(P(a,b),a?P(inv[a],div(b,m(a,L))):[0,pow(inv[b],d)],
      L,b?P(div(a,m(b,L)),inv[b]):[0,pow(inv[a],d)]);
  }
  assert.equal(seen.size,q*q-1);
  for(const r of nz)if(r!==1) {
    const s=div(1^pow(r,d+1),1^pow(r,d));
    assert.equal(pow(s,d),1^pow(r,d));
    assert.equal(pow(r,th*th),m(r,r));
  }
  console.log('Suzuki q='+q+' | distinct big-cell identities='+seen.size);
  if(n<=5)productRegression({name:'Suzuki q='+q,rows,m,inv,pairT:t=>inv[t],
    act:([x,z],t)=>[m(x,t),m(z,pow(t,d))],
    prod:([x,z],[y,w])=>[x^y,z^w^m(x,pow(y,th))],U,times,checkMatrices:n===3});
}

function unitary(n) {
  const F=binary(n),{q}=F,E=quadratic(F);
  const {mul:m,norm,trace,div,bar,inv,pow}=E;
  const {J,times}=matrix(3,m);
  const U=([x,y])=>[1,x,y,0,1,bar(x),0,0,1];
  const T=d=>[d,0,0,0,div(bar(d),d),0,0,0,inv[bar(d)]];
  const j=([x,y])=>[x,bar(y)];
  const f=([x,y])=>[div(x,y),inv[y]];
  const h=([,y])=>inv[bar(y)];
  const act=([x,y],d)=>[div(m(x,bar(d)),m(d,d)),div(y,norm(d))];
  const line=x=>div(bar(x),x);
  const charts=new Set(), kernels=new Set(), allDiagonal=new Set(), rows=new Map();
  const W=new Set(E.nz.filter(d=>norm(d)===1).map(d=>act([1,0],d)[0]));
  assert.equal(W.size,(q+1)/gcd(3,q+1));
  const r=range(q+2).find(p=>p>1&&W.size%p===0);
  const zeta=[...W].find(x=>x!==1&&pow(x,r)===1);
  const alpha=trace(zeta);
  assert.ok(alpha);
  const A=F.all.map(z=>z===alpha?q:F.inv[z^alpha]).concat([0]);
  const wLine=line(zeta);
  const chart=([x,y])=>F.all.map(z=>line(div(x,y^z))).concat([line(x)]);
  const byTrace=F.all.map(t=>E.all.filter(y=>trace(y)===t));
  let count=0, normal=0, fieldFixed=0;
  for(const x of E.all) for(const y of byTrace[norm(x)]) {
    if(!y)continue;
    const p=[x,y], d=h(p), fp=f(p),gp=j(f(j(p)));
    assert.deepEqual(times(J,U(p),J),times(U(gp),T(d),J,U(fp)));
    if(n<=3)rows.set(key(p),{x:p,g:gp,h:d,f:fp});
    assert.deepEqual(f(fp),p);
    assert.deepEqual(j(f(j(f(p)))),act(f(j(p)),d));
    allDiagonal.add(d);
    count++;
    if(!x)continue;
    const P=chart(p);
    assert.equal(new Set(P).size,q+1);
    charts.add(key(P));
    const Q=chart(fp);
    assert.equal(Q[q],P[0]);
    assert.equal(Q[0],P[q]);
    for(const z of F.nz)assert.equal(Q[z],P[F.inv[z]]);
    if(!P.every((v,i)=>m(wLine,v)===P[A[i]]))continue;
    normal++;
    assert.equal(y,inv[zeta]);
    assert.equal(norm(x),alpha);
    assert.deepEqual(fp,[m(x,zeta),bar(y)]);
    assert.deepEqual(act(p,d),[m(x,pow(zeta,3)),y]);
    if(n===3 && pow(x,4)===x && pow(y,4)===y)fieldFixed++;
    for(const z of F.nz) {
      const [u,v]=f([x,y^z]);
      const zz=m(z,z), iz=inv[zeta];
      const g=m(pow(iz,2),u);
      assert.deepEqual([m(m(u,iz),z),m(v,zz)^z],
        [g^m(iz,x),v^y^m(g,bar(m(iz,x)))]);
      assert.equal(m(z,div(u,x)),1^m(iz,div(u,x)));
    }
  }
  for(const d of E.nz)if(act([1,1],d).every(a=>a===1))kernels.add(d);
  assert.equal(kernels.size,gcd(3,q+1));
  assert.equal(allDiagonal.size,q*q-1);
  assert.equal(count,q**3-1);
  assert.equal(charts.size,q*(q*q-1));
  assert.equal(normal,q+1);
  if(n===3)assert.equal(fieldFixed,3);
  console.log('Unitary q='+q+' | big-cell identities='+count+' | charts='+charts.size+
    ' | normalized='+normal+' | prime='+r+(n===3?' | field-fixed normalized='+fieldFixed:''));
  if(n<=3)productRegression({name:'Unitary q='+q,rows,m,inv,pairT:d=>inv[bar(d)],act,
    prod:([x,y],[a,b])=>[x^a,y^b^m(x,bar(a))],U,times,checkMatrices:n===2});
}

// Search all candidate exponents in the two-field-coefficient elimination.
// Keep epsilon=1, fixed by every field automorphism, to test the largest set.
function fieldElimination(n) {
  const {q,nz,pow,mul}=binary(n);
  const valid=[], oddPowers=range(n).filter(j=>(n/gcd(n,j))%2);
  let tested=0;
  for(const j of oddPowers) {
    const d=1+2**j, h=nz.find(e=>e*d%(q-1)===2);
    assert.ok(h);
    const L=range(q).map(x=>pow(x,h));
    for(const k of oddPowers)for(const alpha of nz) {
      tested++;
      const tau=x=>pow(x,2**k);
      if(nz.every(x=>{
        const D=L[alpha^x],S=tau(L[x]),R=tau(S);
        return D===(1^R)&&mul(D,S)===mul(tau(D),R);
      }))valid.push([j,k,alpha]);
    }
  }
  assert.deepEqual(valid,[[0,0,1]]);
  console.log('Field q='+q+' | exponent and trace candidates='+tested+' | survivors=1');
}

for(const n of [2,3,4])linear(n);
for(const n of [3,5,7])suzuki(n);
for(const n of [2,3,4,5])unitary(n);
for(const n of [2,3,4,5,6,7,8,9])fieldElimination(n);
