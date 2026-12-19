// Independent checks for Spread.md and CenterAction.md.
import assert from "node:assert/strict";
const list=(n,f=i=>i)=>Array.from({length:n},(_,i)=>f(i));
const mod=(x,p)=>(x%p+p)%p;
function directions(p){
  const ns=list(p).slice(1).find(a=>!list(p).some(x=>x*x%p===a));
  const pair=(a,b)=>mod(a,p)+p*mod(b,p);
  const mul=(u,v)=>{
    const a=u%p,b=Math.floor(u/p),c=v%p,d=Math.floor(v/p);
    return pair(a*c+ns*b*d,a*d+b*c);
  };
  const units=list(p*p).slice(1),scalars=list(p).slice(1);
  const sq=[...new Set(units.map(x=>mul(x,x)))];
  const line=x=>Math.min(...scalars.map(t=>mul(t,x)));
  const direction=[...new Set(units.map(line))];
  const orbit=x=>[...new Set(sq.map(c=>line(mul(c,x))))];
  const orb=[orbit(1),orbit(units.find(x=>!sq.includes(x)))];
  assert.equal(direction.length,p+1);
  assert.equal(new Set(orb.flat()).size,p+1);
  assert(orb.every(t=>t.length===(p+1)/2));
  // Mixed weight directions are indexed by the value on the extra C_p.
  for(const d of direction){
    const planes=new Set();
    for(const a of scalars){
      const characters=new Set(scalars.map(t=>mul(t,d)*p+mod(a*t,p)));
      assert.equal(characters.size,p-1);
      for(const x of characters){assert(!planes.has(x));planes.add(x)}
      // The same direction cannot pair into a U-trivial, P0-nontrivial value.
      for(const x of characters){
        const u=Math.floor(x/p),t=x%p;
        const inv=pair(-(u%p),-Math.floor(u/p));
        assert(characters.has(inv*p+mod(-t,p)));
      }
    }
    assert.equal(planes.size,(p-1)**2);
  }
  const bar=x=>pair(x%p,-Math.floor(x/p));
  const fieldInv=units.filter(c=>mul(c,bar(c))===1);
  assert.equal(fieldInv.length,p+1);
  for(const c of fieldInv){
    const act=x=>line(mul(c,bar(x)));
    assert.equal(direction.filter(x=>act(x)===x).length,2);
    for(const L of orb)assert(L.some(x=>act(x)!==x));
  }
  let d=1;for(let k=2;k!==1;k=2*k%p)d++;
  const k=d*Math.ceil(((p-1)**2*d/4-2)/d);
  assert(k>4*p-6);
  assert((p-1)*(k-2)>(k+2)*(p-2));
  console.log("p",p,"line orbits",orb.map(o=>o.length),"planes per direction",p-1,
    "field involutions",fieldInv.length,"first central rank left by (6)",k);
}
for(const p of [5,7,11,13,17,19,23,29,31])directions(p);

function matrix(r){
  const q=2**r,poly={4:7,8:11,16:19,32:37,64:67}[q];
  const E=list(q),nz=E.slice(1);
  const table=E.map(x=>E.map(y=>{
    let a=x,c=0;
    for(;y;y>>=1){
      if(y&1)c^=a;
      a<<=1;if(a&q)a^=poly;
    }
    return c;
  }));
  const inv=table.map(row=>row.indexOf(1));
  assert(inv.slice(1).every(x=>x>0));
  // V=F_q^2, first coordinate A, second coordinate D.
  const F=list(q*q,v=>[v%q,Math.floor(v/q)]);
  const X=(t,[a,b])=>[a^table[t][b],b],Y=(t,[a,b])=>[a,b^table[t][a]];
  const W=(t,v)=>X(t,Y(inv[t],X(t,v)));
  const key=([a,b])=>a+q*b;
  const A=E.map(a=>[a,0]),D=E.map(b=>[0,b]);
  const spread=[A,...E.map(t=>D.map(v=>X(t,v)))];
  const count=list(q*q,()=>0);
  for(const family of spread)for(const v of family)count[key(v)]++;
  assert.equal(count[0],q+1);assert(count.slice(1).every(n=>n===1));
  for(const t of nz){
    for(const v of F)assert.deepEqual(W(t,v),[table[t][v[1]],table[inv[t]][v[0]]]);
    const images=new Set(nz.map(s=>key(W(s,W(t,[1,0])))));
    assert.deepEqual(images,new Set(nz));
  }
  console.log("Binary dimension",2*r,"full spread",spread.length,"nonzero vectors",q*q-1);
  if(r>4)return;

  // Stabilizers and products computed in the matrix groups themselves.
  const code=([a,b,c,d])=>a+q*(b+q*(c+q*d));
  const decode=x=>list(4,j=>(x>>>(r*j))&(q-1));
  const all=[];
  for(const a of E)for(const b of E)for(const c of E)for(const d of E)
    if((table[a][d]^table[b][c])===1)all.push(code([a,b,c,d]));
  assert.equal(all.length,q*(q*q-1));
  const xy=([a,b,c,d],[x,y,z,w])=>[
    table[a][x]^table[b][z],table[a][y]^table[b][w],
    table[c][x]^table[d][z],table[c][y]^table[d][w]];
  const I=code([1,0,0,1]);
  const U=E.map(b=>[1,b,0,1]),L=E.map(c=>[1,0,c,1]);
  const subgroup=gens=>{
    const D=new Set([I]);
    for(const h of D){
      const m=decode(h);
      for(const g of gens)D.add(code(xy(m,g)));
    }
    return [...D].map(decode);
  };
  const full=subgroup([...U,...L]);
  assert.equal(full.length,all.length);
  for(const t of nz)for(const s of nz){
    const u=xy(U[t],L[s]);let v=u,n=1;
    while(code(v)!==I){v=xy(v,u);n++;assert(n<=q+1)}
    assert(n&1);
  }
  if(r!==3)return;
  // List every additive subspace of F_8 as a possible parameter group.
  const spaces=[];
  for(let mask=1;mask<1<<q;mask++){
    const P=E.filter(i=>mask>>i&1);
    if(P.length>1&&P.every(x=>P.every(y=>P.includes(x^y))))spaces.push(P);
  }
  assert.equal(spaces.length,15);
  let cases=0,partial=0;
  for(const P of spaces)for(const R of spaces){
    const J=subgroup(P.map(t=>U[t]).concat(R.map(t=>L[t])));
    const stabil=J.filter(([a,b,c,d])=>!b);
    if(P.length===4){
      partial++;
      // A shear image of index two cannot coexist with the pointwise
      // stabilizer conclusion of section 6.
      assert(stabil.some(([a,b,c,d])=>d!==1)||J.some(([a,b,c,d])=>!c&&a===1&&!P.includes(b)));
    }
    if(stabil.every(([a,b,c,d])=>d===1)){
      assert.equal(P.length,2);assert.equal(R.length,2);
    }
    cases++;
  }
  console.log("F8 shear pairs",cases,"with upper index two",partial);
}
for(let r=2;r<=6;r++)matrix(r);
