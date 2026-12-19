// Checks of Types.md on the rank-one unitary generators and both binary signs.
import assert from "node:assert/strict";
const list=(n,f=i=>i)=>Array.from({length:n},(_,i)=>f(i));
function unitary(q){
  const r=q*q,poly={4:7,16:19,64:67,256:283}[r];
  const M=list(r,x=>list(r,z=>{
    let y=0,a=x;
    for(;z;z>>=1){
      if(z&1)y^=a;
      a<<=1;if(a&r)a^=poly;
    }
    return y;
  }));
  const pow=(x,n)=>{let y=1;for(;n;n>>=1,x=M[x][x])if(n&1)y=M[y][x];return y};
  const bar=list(r,x=>pow(x,q)),inv=list(r,x=>pow(x,r-2));
  const norm=a=>M[a][bar[a]],tr=a=>a^bar[a];
  const pairs=[];
  for(let a=0;a<r;a++)for(let c=0;c<r;c++)if(norm(a)===tr(c))pairs.push([a,c]);
  assert.equal(pairs.length,q**3);
  const n=(a,c,[x,y,z])=>[x^M[y][c]^M[bar[a]][z],y,z^M[y][a]];
  const w=([x,y,z])=>[y,x,z];
  const e=[1,0,0],f=w(e);
  const herm=([x,y,z])=>M[bar[x]][y]^M[bar[y]][x]^norm(z);
  const choices=new Set();
  for(const [a,c] of pairs){
    const v=n(a,c,f);assert.equal(herm(v),0);
    if(!c)continue;
    const a0=M[a][inv[c]],c0=inv[c];
    assert.equal(norm(a0),tr(c0));
    // The inverse of n(a,c) is n(a,bar(c)).
    assert.deepEqual(w(n(a0,bar[c0],w(v))),[c,0,0]);
    choices.add(c);
  }
  assert.equal(choices.size,r-1);
  for(const [a,c] of pairs)for(const v of [e,f,[0,0,1],[2,1,3]]){
    assert.equal(herm(n(a,c,v)),herm(v));
    assert.deepEqual(n(a,bar[c],n(a,c,v)),v);
  }
  if(q>4){
    console.log("SU3("+q+") all translation parameters",pairs.length,"torus scalars",choices.size);
    return;
  }
  // Encode the three columns, then take the orbit of the identity under w
  // and a minimal list of generators of the order-q^3 translation group.
  const basis=[];
  for(let i=1;i<r;i*=2)basis.push(pairs.find(([a])=>a===i));
  const maps=basis.map(([a,c])=>v=>n(a,c,v));
  maps.push(w);
  const code=([a,b,c])=>a+r*(b+r*c),r3=r**3;
  const columns=list(r3,x=>[x%r,Math.floor(x/r)%r,Math.floor(x/(r*r))]);
  const action=maps.map(g=>columns.map(c=>code(g(c))));
  const gen=(maps,initial)=>{
    const orbit=new Set([initial]);
    for(const x of orbit)for(const g of maps)orbit.add(g[x%r3]+r3*(
      g[Math.floor(x/r3)%r3]+r3*g[Math.floor(x/(r3*r3))]));
    return orbit;
  };
  const identity=code(e)+r3*(code(f)+r3*code([0,0,1]));
  const radical=gen(action.slice(0,-1),identity);
  assert.equal(radical.size,pairs.length);
  const whole=gen(action,identity);
  assert.equal(whole.size,q**3*(q**3+1)*(q**2-1));
  console.log("SU3("+q+") generated order",whole.size,"radical",radical.size);
}
for(const q of [2,4,8,16])unitary(q);

function parity(x){x^=x>>4;x^=x>>2;return (x^(x>>1))&1}
function binary(minus){
  const all=list(256),I=list(8,i=>1<<i);
  const norm=x=>parity((x&15)&(x>>4))^(minus?parity(x&136):0);
  const beta=(x,y)=>norm(x)^norm(y)^norm(x^y);
  const units=all.filter(x=>norm(x));
  assert.equal(units.length,minus?136:120);
  const sym=units.map(v=>all.map(x=>beta(v,x)?x^v:x));
  const rank=A=>{
    const rows=new Uint8Array(8);
    let n=0;
    for(let x of A)while(x){
      const i=31-Math.clz32(x);
      if(!rows[i]){rows[i]=x;n++;break}
      x^=rows[i];
    }
    return n;
  };
  let A=I,seed=127,checks=0,singularChecks=0;
  // Deterministic walk in O(8,2), checking each right-rank transition
  // equivalently by multiplying all symmetries on the left.
  for(let i=0;i<1024;i++){
    const r=rank(A.map((v,j)=>v^I[j]));
    assert.equal(r%2,i%2);
    for(const s of sym){
      const t=rank(A.map((v,j)=>s[v]^I[j]));
      assert.equal(Math.abs(r-t),1);checks++;
    }
    if(i%2===0&&r){
      const act=x=>A.reduce((v,c,j)=>x&(1<<j)?v^c:v,0);
      const fixed=all.filter(x=>act(x)===x);
      const two=I.every(x=>{let v=x;for(let j=0;j<8;j++)v=act(v);return v===x});
      if(two){
        assert(fixed.some(x=>x&&!norm(x)&&fixed.every(y=>!beta(x,y))));
        singularChecks++;
      }
    }
    seed=(Math.imul(1664525,seed)+1013904223)>>>0;
    const s=sym[seed%sym.length];A=A.map(v=>s[v]);
  }
  assert(singularChecks>0);
  console.log("O"+(minus?"-":"+")+"8(2) rank changes",checks,"cyclic 2-group radicals",singularChecks);
}
binary(false);binary(true);
