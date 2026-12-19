// Small finite checks of the block exclusions. Run with node blocks.mjs.
import assert from 'node:assert/strict';
const range=n=>Array.from({length:n},(_,i)=>i);
const seq=(q,f)=>Array.from({length:q},(_,i)=>f(i));
const unique=a=>[...new Set(a)];
const id='01234', mulP=(a,b)=>[...b].map(i=>a[i]).join('');
function permutationGroup(gens) {
  const S=new Set([id]);
  for(const g of S) for(const h of gens) S.add(mulP(g,h));
  return [...S].sort();
}
const act=(p,x)=>range(5).reduce((y,i)=>y|(((x>>i)&1)<<p[i]),0);
const parity=x=>x.toString(2).split('1').length%2===1;
const all=range(32).filter(parity);
function deleted() {
  const S4=permutationGroup(['10234','12304']);
  const reg=permutationGroup(['10324','23014']);
  const swap=permutationGroup(['10234','01324']), c='01342';
  const W=permutationGroup(reg.concat(swap));
  const U=all.filter(x=>(x&3)===0);
  assert.deepEqual([S4.length,reg.length,swap.length,W.length,U.length],[24,4,4,8,4]);
  assert.equal(permutationGroup(W.concat([c])).length,120);
  assert.deepEqual(all.filter(x=>(x^act(c,x)^act(c,act(c,x)))===0),U);
  assert(U.some(x=>act('01324',x)!==x));
  assert.equal(act(c,3),3);
  const invol=S4.filter(p=>p!==id&&mulP(p,p)===id);
  const cand=new Map();
  for(const mask of range(1<<invol.length).slice(1)) {
    const X=invol.filter((p,j)=>(mask>>j)&1);
    if(!X.every(a=>X.every(b=>mulP(a,b)===mulP(b,a)))) continue;
    const A=permutationGroup(X);
    if(!reg.every(r=>A.every(a=>A.includes(mulP(mulP(r,a),r)))))continue;
    cand.set(A.join(),A);
  }
  const pass=[];
  for(const A of cand.values()) {
    const fix=all.filter(x=>A.every(a=>act(a,x)===x));
    const quad=all.every(x=>A.every(a=>fix.includes(x^act(a,x))));
    if(quad && all.length<=A.length*fix.length) pass.push(A);
    if(A.join()===reg.join()) assert(!quad);
  }
  assert.equal(pass.length,3);
  assert(pass.every(A=>A.length===4&&A.filter(p=>p.split('').filter((v,i)=>+v!==i).length===2).length===2));
  assert(pass.some(A=>A.join()===swap.join()));
  console.log('Deleted module. Candidates, survivors and generated order',cand.size,pass.length,120);
}

function field(n,poly) {
  const q=1<<n, F=range(q);
  const prod=seq(q,aa=>seq(q,b=>{
    let v=0,a=aa;
    while(b) {
      if(b&1)v^=a;
      a<<=1;
      if(a&q)a^=poly;
      b>>=1;
    }
    return v;
  }));
  // The coefficient loop above receives a fresh value of a per product.
  const m=(a,b)=>prod[a][b];
  for(const a of F.slice(1))assert(prod[a].includes(1));
  const frob=(a,k)=>{while(k--)a=m(a,a);return a;};
  const root=F.map(a=>frob(a,n-1));
  assert(F.every(a=>m(root[a],root[a])===a));
  return {F,n,q,m,frob,root};
}
function modules({F,n,q,m,frob,root}) {
  const nonzero=F.slice(1), inv=a=>nonzero.find(b=>m(a,b)===1);
  for(let d=0;d<=n;d++) {
    const mask=(1<<d)-1;
    const image=new Set();
    for(const b of nonzero)for(const t of nonzero) {
      image.add(m(b,t)+q*(m(b,root[t])&mask));
    }
    for(const w of F) for(const a of range(1<<d))
      assert.equal(image.has(w+q*a),w!==0&&(a!==0||d<n));
  }
  const g=b=>b?inv(m(b,b)):0;
  const additive=F.every(b=>F.every(c=>g(b^c)===(g(b)^g(c))));
  assert.equal(additive,q===4);
  if(q===4) for(const c of nonzero) for(const d of F) {
    const ker=F.filter(b=>m(c,m(b,b))===m(d,b));
    assert(ker.length<q);
    assert.equal(ker.length,d?2:1);
    assert.equal(nonzero.every(a=>ker.every(b=>ker.includes(m(a,b)))),!d);
  }
  // Independent axis scalars on the symplectic shape.
  const scales=new Set();
  for(const l of nonzero)for(const u of nonzero){
    const a=m(m(u,u),inv(l)),b=frob(m(l,inv(u)),1);
    assert.equal(m(a,b),l);
    assert.equal(m(a,root[b]),u);
    scales.add(a+q*b);
  }
  assert.equal(scales.size,(q-1)**2);
  console.log('Module displacements, scalar pairs and diagonal graph',q,scales.size,additive);
}
function sylow({F,n,q,m,frob,root},symp) {
  // R elements are packed in blocks b,t,w,z (last omitted in UT3).
  const size=q**(symp?4:3), mask=q-1;
  const b=r=>r&mask,t=r=>(r>>n)&mask,w=r=>(r>>(2*n))&mask,z=r=>r>>(3*n);
  const delta=(a,c)=>m(a,c)+(symp?q*m(a,root[c]):0);
  const add=(x,y)=>x^y^(delta(b(x),t(y))<<(2*n));
  const vec=(a,c,d=0,e=0)=>a+q*(c+q*(d+q*e));
  const gens=range((symp?4:3)*n).map(i=>1<<i);
  const tau=h=>r=>vec(frob(b(r),h),frob(t(r),h),frob(w(r),h),frob(z(r),h));
  const swap=r=>{
    const a=symp?root[t(r)]:t(r), c=b(r);
    const cent=symp?z(r)+q*root[w(r)]:w(r);
    return vec(a,c,cent^delta(a,c));
  };
  const two=n&(-n), h=symp?(n/two+1)/2:0;
  const sigma=tau(h),graph=r=>sigma(swap(r));
  const all=range(size), tor=all.filter(r=>!b(r)&&!t(r));
  const checkMap=(map,k)=>{
    const image=all.map(r=>map(r));
    assert.equal(unique(image).length,size);
    for(const a of gens)for(const r of all)assert.equal(image[add(a,r)],add(image[a],image[r]));
    let p=gens;
    for(let j=1;j<=k;j++){
      p=p.map(g=>image[g]);
      assert.equal(p.every((r,i)=>r===gens[i]),j===k);
    }
  };
  checkMap(graph,symp?2*two:2);
  assert(all.every(r=>(add(r,r)===0)===(!b(r)||!t(r))));
  assert.equal(all.filter(r=>add(r,r)===0).length,(2*q-1)*tor.length);
  for(const r of all) {
    const central=gens.every(a=>add(r,a)===add(a,r));
    assert.equal(central,!b(r)&&!t(r));
  }
  const inspect=(name,map,kind)=>{
    checkMap(map,2);
    const fixed=all.filter(r=>map(r)===r);
    const lift=all.filter(r=>add(r,map(r))===0);
    const fixedOnB=tor.filter(r=>map(r)===r);
    assert.equal(fixed.length,kind==='linear'?q:symp?q*q:q*Math.sqrt(q));
    if(kind==='linear')assert.deepEqual(fixed,tor);
    else {
      assert.equal(unique(tor.map(r=>r^map(r))).length,fixedOnB.length);
      let good=false;
      for(const a of fixed)for(const c of fixed) {
        const d=add(a,c)^add(c,a);
        if(w(d)!==0&&(!symp||z(d)!==0)){good=true;break;}
      }
      assert(good);
    }
    assert.equal(lift.length*fixed.length,size);
    // R-conjugates of the chosen involution in its coset.
    const orbit=unique(all.map(r=>add(add(r,add(r,r)),map(r))));
    assert.deepEqual(new Set(orbit),new Set(lift));
    console.log('q, |R|, map, centralizer and coset involutions',q,size,name,fixed.length,lift.length);
    return lift.length;
  };
  let linear;
  if(!symp)linear=inspect('linear graph',graph,'linear');
  else if(two===1)inspect('axis swap',graph,'twisted');
  if(two>1) {
    const f=tau(n/2);
    const count=inspect('field',f,'field');
    if(!symp) {
      const twist=inspect('twisted graph',r=>f(graph(r)),'twisted');
      assert.equal(twist,count);
      assert.equal(linear,twist*Math.sqrt(q));
      assert.equal(linear%2,0);
    }
  }
}
deleted();
for(const [n,p] of [[2,7],[3,11],[4,19],[6,67]]) {
  const F=field(n,p); modules(F);
  if(n<=4) {sylow(F,false);sylow(F,true);}
}
