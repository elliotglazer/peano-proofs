// Tests for primitive rank estimates, small group identifications and dimension-three tensors.
import assert from 'node:assert/strict';
const seq=(n,f)=>Array.from({length:n},(_,i)=>f(i));
const range=n=>seq(n,i=>i);
const compose=(a,b)=>b.map(i=>a[i]);
function check168() {
  const t=[1,2,3,4,5,6,0,7],s=[7,6,3,2,5,4,1,0];
  const a=[0,4,1,5,3,7,2,6],b=[0,1,2,3,6,7,4,5];
  for(const p of [a,b])for(const i of p)for(const j of p)assert.equal(p[i^j],p[i]^p[j]);
  const G=new Map(), first=new Set(),second=new Set(),stack=[[range(8),range(8)]];
  while(stack.length) {
    const [x,y]=stack.pop(),k=x.join('')+y.join('');
    if(G.has(k))continue;
    first.add(k.slice(0,8));second.add(k.slice(8));G.set(k,1);
    assert(G.size<=168);
    for(const [c,d] of [[t,a],[s,b]])stack.push([compose(x,c),compose(y,d)]);
  }
  assert.deepEqual([G.size,first.size,second.size],[168,168,168]);
  console.log('Paired order and projections',G.size,first.size,second.size);
}

function ord(m) {
  let x=1;
  for(let r=1;r<=64;r++){x=2*x%m;if(x===1)return r;}
  return 0;
}
function primePowers(m) {
  const out=[];
  for(let p=3;p*p<=m;p+=2) {
    if(m%p)continue;
    let v=1;
    while(m%p===0){m/=p;v*=p;}
    out.push(v);
  }
  if(m!==1)out.push(m);
  return out;
}
function primitive() {
  const samples=[];
  for(let n=1;n<=32;n++) {
    const p=primePowers(2**n+1).find(s=>ord(s)===2*n);
    assert(p!==undefined);samples.push(p);
  }
  assert.equal(samples[2],9);
  console.log('Norm-one torus prime powers for n=1 through 32',samples.join(' '));
}
function field(n) {
  const size=1<<n, poly=({2:7,3:11,4:19,6:67})[n],F=range(size);
  const M=seq(size,x=>seq(size,y=>{
    let t=0,a=x;
    while(y){
      if(y&1)t^=a;
      a<<=1;if(a&size)a^=poly;y>>=1;
    }
    return t;
  }));
  const inv=F.map(a=>M[a].indexOf(1));
  assert(F.slice(1).every(a=>inv[a]>0));
  const pow=(a,k)=>{let b=1;while(k--)b=M[a][b];return b;};
  return {M,inv,F,pow};
}
function rank(rows,{M,inv}) {
  const A=rows.map(r=>Uint8Array.from(r)),n=A.length;
  let r=0;
  for(let col=0;col<A[0].length&&r<n;col++) {
    let j=r;while(j<n&&!A[j][col])j++;
    if(j===n)continue;
    [A[j],A[r]]=[A[r],A[j]];
    for(let k=r+1;k<n;k++) {
      if(!A[k][col])continue;
      const mul=M[M[A[k][col]][inv[A[r][col]]]];
      for(let h=col;h<A[k].length;h++)A[k][h]^=mul[A[r][h]];
    }
    r++;
  }
  return r;
}
function tensors(n,unitary) {
  const q=1<<n,K=field(unitary?2*n:n),{M,F,pow}=K;
  const U=[];
  if(unitary) {
    for(const x of F)for(const z of F)if((z^pow(z,q))===M[x][pow(x,q)])U.push([x,pow(x,q),z]);
  } else for(const x of F)for(const y of F)for(const z of F)U.push([x,y,z]);
  assert.equal(U.length,q**3);
  let total=0;
  const vectors=U.map(([x,y,z])=>{
    const v=[1,x,z],d=[M[x][y]^z,y,1];
    const raw=v.flatMap(a=>d.map(b=>M[a][b]));
    assert.equal(raw[0]^raw[4]^raw[8],0);
    total^=pow(raw[6],q-1);
    let factor=raw.slice(0,8),row=[1];
    for(let i=0;i<n;i++) {
      row=row.flatMap(a=>factor.map(b=>M[a][b]));
      factor=factor.map(a=>M[a][a]);
    }
    return row;
  });
  assert.equal(total,1);
  assert.equal(rank(vectors,K),q**3);
  console.log('Full tensor orbit order and rank',unitary?'SU':'SL',q,vectors.length,q**3);
}
function digits() {
  for(let n=2;n<=7;n++)for(const unitary of [false,true]){
    const q=1<<n, vis=new Set();
    const dual=([a,b])=>[b,a];
    const twist=([a,b])=>[
      (2*a)%q+((unitary?b:a)>=(q>>1)?1:0),
      (2*b)%q+((unitary?a:b)>=(q>>1)?1:0)
    ];
    for(const a of range(q))for(const b of range(q)) {
      if((!a&&!b)||vis.has(a+q*b))continue;
      const orbit=[[a,b]];let d=0;
      if(!unitary)orbit.push(dual([a,b]));
      for(const v of orbit){
        const label=v[0]+q*v[1];if(vis.has(label))continue;
        vis.add(label);orbit.push(twist(v));
        let dim=1,triv=1;
        for(let i=0;i<n;i++) {
          const bit=1<<i;
          if((v[0]&bit)&&(v[1]&bit)){dim*=8;triv=0;}
          else if((v[0]|v[1])&bit)dim*=3;
        }
        d+=(dim-triv)/2;
      }
      assert(d>=2*n);
    }
    assert.equal(vis.size,q*q-1);
  }
  console.log('Digit rank bounds checked through n=7');
}
check168();primitive();digits();
for(const n of [2,3])for(const unitary of [false,true])tensors(n,unitary);

function sp4(n) {
  const K=field(n),{F,M,pow}=K,q=1<<n;
  function theta([a,b,c,d]) {
    const ab=M[a][b];
    return [c,ab^M[M[a][a]][c]^d,M[a][a],M[b][b]^M[ab][c]^M[c][d]];
  }
  const mat=([a,b,c,d])=>[[1,a,b,d],[0,1,c,b^M[a][c]],[0,0,1,a],[0,0,0,1]];
  const pairs=[[0,1],[0,2],[1,3],[2,3]];
  const wedge=U=>pairs.map(([i,j])=>pairs.map(([k,l])=>M[U[i][k]][U[j][l]]^M[U[i][l]][U[j][k]]));
  const diff=U=>U.map((v,i)=>v.map((x,j)=>x^(i===j?1:0)));
  const rows=[];
  let sum=0,inv=0;
  for(const a of F)for(const b of F)for(const c of F)for(const d of F) {
    const x=[a,b,c,d],y=theta(x);
    assert.deepEqual(theta(y),x.map(z=>M[z][z]));
    const v=mat(x),w=mat(y);
    assert.deepEqual(wedge(v),w);
    if(!(a&&c)&&x.some(Boolean)){
      inv++;
      assert(rank(diff(v),K)+rank(diff(w),K)>=3);
    }
    sum^=pow(M[d][y[3]],q-1);
    if(q===4) {
      const factor=v[0].flatMap(r=>w[0].map(t=>M[r][t]));
      rows.push(factor.flatMap(r=>factor.map(t=>M[r][M[t][t]])));
    }
  }
  assert.equal(sum,1);
  assert.equal(inv,2*q**3-q*q-1);
  if(q===4)assert.equal(rank(rows,K),q**4);
  console.log('Sp4 exterior map, involutions, full orbit sum and rank',q,inv,sum,q===4?rows.length:'sum only');
}
sp4(2);sp4(3);
