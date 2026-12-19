// Projective-line overgroup checks. Run with node oddlinear.mjs.
import assert from 'node:assert/strict';
const seq=(n,f)=>Array.from({length:n},(_,i)=>f(i));
const range=n=>seq(n,i=>i);
const id=n=>seq(n,i=>String.fromCharCode(65+i)).join('');
const perm=a=>a.map(i=>String.fromCharCode(65+i)).join('');
function prod(a,b) {
  let c='';
  for(let i=0;i<a.length;i++)c+=a[b.charCodeAt(i)-65];
  return c;
}
function closure(gens) {
  const one=id(gens[0].length), G=new Set([one]);
  for(const g of G)for(const h of gens)G.add(prod(g,h));
  return G;
}
const order=g=>closure([g]).size;
function inv(g) {const one=id(g.length); let a=one;while(prod(a,g)!==one)a=prod(a,g);return a;}
const conj=(a,g)=>prod(prod(inv(g),a),g);
function field(q) {
  const p=q===9?3:q,F=range(q),x=a=>a%p,y=a=>Math.floor(a/p);
  const elt=(a,b)=>((a%p+p)%p)+p*((b%p+p)%p);
  const plus=(a,b)=>elt(x(a)+x(b),y(a)+y(b)),neg=a=>elt(-x(a),-y(a));
  const m=(a,b)=>elt(x(a)*x(b)-y(a)*y(b),x(a)*y(b)+y(a)*x(b));
  const div=(a,b)=>F.find(c=>m(c,b)===a);
  for(const a of F.slice(1))assert.notEqual(div(1,a),undefined);
  const matrix=(a,b,c,d)=>{
    assert.notEqual(plus(m(a,d),neg(m(b,c))),0);
    return perm(range(q+1).map(t=>{
      const u=t===q?a:plus(m(a,t),b),v=t===q?c:plus(m(c,t),d);
      return v===0?q:div(u,v);
    }));
  };
  return {matrix,plus,neg,m,F};
}
function witnesses(name,N,Wgens,Dorder) {
  const W=closure(Wgens);
  const one=id(Wgens[0].length);
  let a=null;
  for(const g of N) {
    if(g===one||W.has(g))continue;
    const A=closure(Wgens.concat(g));
    if(A.size===Dorder)continue;
    if(a===null){a=[g,A];continue;}
    const H=closure(Wgens.concat(a[0],g));
    if(H.size===Dorder) {
      console.log(name,{W:W.size,gens:Wgens,u:a[0],v:g,orders:[a[1].size,A.size,H.size]});
      return;
    }
  }
  assert.fail('No witnesses for '+name);
}
function check(q) {
  const {matrix,neg,m,F}=field(q);
  const one=id(q+1),s=matrix(0,neg(1),1,0), u=matrix(1,1,0,1);
  const Ngens=[s,u];if(q===9)Ngens.push(matrix(1,3,0,1));
  const N=closure(Ngens), full=q*(q*q-1);
  assert.equal(N.size,full/2);
  const reflection=matrix(neg(1),0,0,1);
  if(q!==9) {
    const r=F.map(a=>matrix(a,neg(1),1,a)).find(g=>order(g)===(q===7?8:4));
    const a=prod(r,r),t=prod(r,reflection);
    const WN=closure([a,t]),W=closure([r,reflection]);
    assert.equal(W.size,(q===7?16:8));
    assert.equal(WN.size,W.size/2);
    assert([...WN].every(g=>N.has(g)));
    assert(!N.has(r));
    if(q===7) {
      const t2=conj(t,r), z=prod(a,a);
      assert.equal(order(prod(t,t2)),4);
      assert.equal(conj(t2,r),prod(z,t));
      assert.equal(order(t),2);
      const E=closure([z,t]);
      const E2=closure([z,t2]);
      assert.equal(E.size,4);assert.equal(E2.size,4);
      assert.equal(closure([...E,...E2]).size,8);
      witnesses('PSL2(7)',N,[a,t],N.size);
    } else {
      witnesses('PSL2(11)',N,[a,t],N.size);
      witnesses('PGL2(11)',N,[r,reflection],full);
    }
    return;
  }
  const d=matrix(4,0,0,1),a=prod(d,d),f=perm(F.map(x=>m(x,m(x,x))).concat(q));
  assert(N.has('EFDHIGBCAJ'));
  assert.equal(closure([s,'EFDHIGBCAJ']).size,60);
  assert.equal(order(d),8); assert.equal(order(f),2);assert(N.has(a));assert(N.has(s));
  const WN=closure([a,s]),r=prod(d,f);
  assert.equal(WN.size,8);assert.equal(closure([d,s,f]).size,32);
  assert.equal(closure(Ngens.concat([d,f])).size,2*full);
  for(const g of N)assert.notEqual(order(prod(g,r)),2);
  const E=closure([prod(a,a),s]);
  for(const g of [d,r]) {
    const Eg=[...E].map(z=>conj(z,g));
    assert.equal(closure([...E,...Eg]).size,8);
  }
  witnesses('PSL2(9)',N,[a,s],N.size);
  witnesses('PSL2(9) with field',N,[a,s,f],full);
}
for(const q of [7,9,11])check(q);
