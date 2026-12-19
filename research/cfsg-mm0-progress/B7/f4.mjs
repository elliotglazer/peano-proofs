// Fixed row F4(2), 52-dimensional integral chart specification of §23.
// Columns of binary matrices are BigInt masks. N and N^2 are integral arrays.
import assert from "node:assert/strict";
const list=(n,f=i=>i)=>Array.from({length:n},(_,i)=>f(i));
const C=[[2,-1,0,0],[-1,2,-2,0],[0,-1,2,-1],[0,0,-1,2]];
const root=[],pos=new Map(),key=x=>x.join("/");
function insert(x){if(!pos.has(key(x))){pos.set(key(x),root.length);root.push(x)}}
const e=(i,v=1)=>list(4,j=>j===i?v:0);
const shift=(x,i,v)=>x.map((t,j)=>j===i?t+v:t);
for(let i=0;i<4;i++)insert(e(i));
for(const x of root)for(let i=0;i<4;i++)
  insert(shift(x,i,-x.reduce((v,t,j)=>v+t*C[j][i],0)));
assert.equal(root.length,48);
const d=52,bit=i=>1n<<BigInt(i),I=list(d,bit);
const matrix=()=>list(d,()=>list(d,()=>0));
function intmul(A,B){
  const D=matrix();
  for(let i=0;i<d;i++)for(let h=0;h<d;h++)if(A[i][h])
    for(let j=0;j<d;j++)D[i][j]+=A[i][h]*B[h][j];
  return D;
}
function chart(i,s){
  const N=matrix();
  for(let j=0;j<4;j++)N[4+pos.get(key(e(i,s)))][j]=Math.abs(C[i][j]);
  root.forEach((x,j)=>{
    if(key(x)===key(e(i,-s))){N[i][j+4]=1;return}
    const next=pos.get(key(shift(x,i,s)));if(next===undefined)return;
    let v=1;while(pos.has(key(shift(x,i,-s*v))))v++;
    N[next+4][j+4]=v;
  });
  const R=intmul(N,N);
  assert.deepEqual(intmul(R,N),matrix());
  return list(d,j=>{
    let c=I[j];
    for(let i=0;i<d;i++){
      assert.equal(R[i][j]%2,0);if((N[i][j]+R[i][j]/2)%2)c^=I[i];
    }
    return c;
  });
}
const mul=(A,B)=>B.map(b=>{
  let t=0n;
  for(let i=0;b;i++,b>>=1n)if(b&1n)t^=A[i];
  return t;
});
const eq=(A,B)=>A.every((x,i)=>x===B[i]),str=A=>A.join(",");
const letters=list(8,a=>chart(a>>1,a%2?-1:1));
for(const A of letters)assert(eq(mul(A,A),I));
const W=list(4,i=>mul(letters[2*i],mul(letters[2*i+1],letters[2*i])));
for(const A of W)assert(eq(mul(A,A),I));
const A=mul(letters[0],letters[1]);
const cube=a=>mul(mul(a,a),a),commute=(a,b)=>eq(mul(a,b),mul(b,a));
const imgs=[{a:A,word:""}],seen=new Set([str(A)]);
for(const {a,word} of imgs)for(let i=0;i<4;i++){
  const z=mul(W[i],mul(a,W[i]));
  if(!seen.has(str(z))){seen.add(str(z));imgs.push({a:z,word:word+i})}
}
assert.equal(imgs.length,24);
for(const {a} of imgs)assert(!eq(a,I)&&eq(cube(a),I));
const tests=[];
for(let i=0;i<8;i++)for(let j=0;j<i;j++){
  const z=mul(letters[i],letters[j]);
  tests.push({c:mul(z,z),i,j});
}
function choose(roots,vals,off){
  if(roots.length===4){
    const used=new Map();
    for(const v of vals.slice(1)){
      const test=tests.find(({c})=>!commute(c,v));
      if(!test)return false;
      const k=test.i+"/"+test.j;used.set(k,(used.get(k)??0)+1);
    }
    assert.deepEqual(roots.map(i=>imgs[i].word),["","121","1213","12132"]);
    assert.equal(vals.length,81);
    assert.equal(used.get("2/0"),80);
    console.log("F4(2): 48 roots, eight signed integral charts, conjugates",imgs.length);
    console.log("Commuting order-three words",roots.map(i=>imgs[i].word));
    console.log("Distinct products",vals.length,"noncentral witnesses",Object.fromEntries(used));
    return true;
  }
  for(let i=off;i<imgs.length;i++){
    const z=imgs[i].a;
    if(roots.some(j=>!commute(imgs[j].a,z)))continue;
    const V=[...vals,...vals.map(x=>mul(x,z)),...vals.map(x=>mul(mul(x,z),z))];
    if(new Set(V.map(str)).size!==V.length)continue;
    if(choose([...roots,i],V,i+1))return true;
  }
  return false;
}
assert(choose([],[I],0));
