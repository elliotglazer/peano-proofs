// B5 quaternion exclusion for the seven integral exceptional tables of v2 §23.
// Build roots/weights directly. A changed ordering of basis labels only conjugates.
import {matrices} from "./matrices.mjs";
import assert from "node:assert/strict";
const size={G2:14,F4:52,E6:27,E7:56,E8:248,"2E6":54,"3D4":24};
const sum=(x,y,c=1)=>x.map((a,i)=>a+c*y[i]);
const same=(x,y)=>x.every((a,i)=>a===y[i]);
const times=(a,b)=>a.reduce((v,s,i)=>v+s*b[i],0);

function chart(tag,q) {
  const n=size[tag], r=Number(tag.at(-1));
  const m=matrices(n,q);
  const {seq,one,tab,add,eq,mul,prod,pow,comm,commute,conj,rank3}=m;
  const nodes=seq(r), unit=i=>nodes.map(j=>+(i===j));
  const edges=tag==="3D4"?[[0,2],[1,2],[3,2]]:
    tag.includes("E")?[[0,2],[1,3],...nodes.slice(2,-1).map(i=>[i,i+1])]:
    nodes.slice(1).map(i=>[i-1,i]);
  const C=nodes.map(i=>unit(i).map(x=>2*x));
  for(const [i,j] of edges)C[i][j]=C[j][i]=-1;
  if(tag==="G2")C[1][0]=-3;
  if(tag==="F4")C[1][2]=-2;
  const columns=nodes.map(i=>C.map(row=>row[i]));
  const adj=["G2","F4","E8"].includes(tag);
  const L=adj?nodes.map(unit):(tag==="3D4"?[3,1,0]:[tag==="E7"?6:0]).map(unit);
  const index=x=>L.findIndex(y=>same(x,y));
  for(const x of L)for(const i of nodes){
    const y=adj?sum(x,unit(i),-times(x,columns[i])):sum(x,C[i],-x[i]);
    if(index(y)<0)L.push(y);
    assert(L.length<=n);
  }
  if(tag==="2E6"){assert.equal(L.length,27);L.push(...L.map(x=>x.map(i=>-i)));}
  assert.equal(L.length+(adj?r:0),n);
  assert.equal(new Set(L.map(String)).size,L.length);
  const weights=L.map(x=>adj?columns.map(y=>times(x,y)):x);
  if(!adj)assert(weights.every(w=>w.every(i=>Math.abs(i)<=1)));
  const i0=({G2:1,F4:0,E6:0,E7:0,E8:0,"2E6":1,"3D4":2})[tag];
  const J=({G2:[0],F4:[1],E6:[2],E7:[2],E8:[2],"2E6":[3],"3D4":[3,1,0]})[tag];
  assert(J.every(j=>C[j][i0]===-1));
  assert.equal(J.reduce((a,j)=>a+C[i0][j],0)%2,-1);

  // In the adjoint model check that all non-special i0-strings are
  // singletons or pairs with weights -1,+1. This check is over the integers.
  if(adj) {
    let pairs=0;
    for(const [h,x] of L.entries()){
      if(Math.abs(x[i0])===1&&x.every((v,j)=>j===i0||!v))continue;
      const a=index(sum(x,unit(i0),-1)),b=index(sum(x,unit(i0)));
      assert(a<0||b<0);
      assert.equal(weights[h][i0],a>=0?1:b>=0?-1:0);
      if(b>=0)pairs++;
    }
    assert(pairs>0);
  }
  // Parameter-one charts below are used only in even characteristic.
  function x(i,s=1,t=1){
    const X=one.slice();
    function set(j,k,coefficient=1,d=1){
      assert(j>=0&&j<n&&k>=0&&k<n);
      let z=coefficient&1;
      for(let l=0;l<d;l++)z=tab[z][t];
      X[j*n+k]=add(X[j*n+k],z);
    }
    if(!adj){
      for(const [k,w] of L.entries())if(w[i]===-s)set(index(sum(w,C[i],s)),k);
    } else {
      const v=unit(i),p=index(v.map(a=>s*a)),u=index(v.map(a=>-s*a));
      for(const j of nodes)set(p,L.length+j,Math.abs(C[i][j]));
      set(L.length+i,u);set(p,u,1,2);
      for(const [k,z] of L.entries()){
        if(k===p||k===u)continue;
        let a=0;
        while(index(sum(z,v,-s*(a+1)))>=0)a++;
        let binom=1;
        for(let b=1;b<=3;b++){
          const j=index(sum(z,v,b*s));if(j<0)break;
          binom=binom*(a+b)/b; assert(Number.isInteger(binom));
          set(j,k,binom,b);
        }
        assert(index(sum(z,v,4*s))<0);
      }
    }
    return X;
  }
  const R=(I,s=1,t=1)=>prod(...I.map(i=>x(i,s,t)));
  const w=I=>prod(R(I),R(I,-1),R(I));
  const sigma=tag==="3D4"?[3,0,2,1]:tag==="2E6"?[5,1,4,3,2,0]:nodes;
  function invariant(M,base){
    const perm=adj?seq(n):L.map(v=>index(nodes.map(i=>v[sigma.indexOf(i)])));
    assert(perm.every(i=>i>=0));assert.equal(new Set(perm).size,n);
    for(let i=0;i<n;i++)for(let j=0;j<n;j++){
      const v=M[i*n+j];
      let u=1;for(let k=0;k<base;k++)u=tab[u][v];
      assert.equal(M[perm[i]*n+perm[j]],u);
    }
    return M;
  }
  return {...m,i0,J,x,R,w,invariant};
}

for(const tag of ["E6","E7","E8","F4","2E6"]){
  const {R,w,comm,eq,conj,rank3,invariant,mul,prod,commute}=chart(tag,2);
  // Pairs of commuting or single nodes (a,b),(c,d). Each pair
  // gives two opposite commutators. The first three words lie in H'.
  const [a,b,c,d]=tag==="F4"?[[0],[1],[3],[2]]:
    tag==="2E6"?[[1],[3],[0,5],[2,4]]:[[0],[2],[1],[3]];
  const tests=[],xs=[];
  for(const [i,j] of [[a,b],[c,d]])for(const s of [1,-1]){
    const A=invariant(R(i,s),2),B=invariant(R(j,s),2);
    const W=invariant(w(j),2),D=comm(A,B);
    assert(eq(conj(D,W),A));
    assert(eq(conj(comm(B,A),invariant(w(i),2)),B));
    tests.push(D,A);
    if(s===1){xs.push(A); if(i===a)xs.push(D);}
  }
  console.log(tag,"rational over F2; witnesses",rank3(xs,tests).join(","));
  // Square in the centralizer of a distinct conjugate.
  const c4=mul(R(a),R(b)),z=xs[1];
  assert(eq(mul(c4,c4),z));
  const u=(tag==="F4"||tag==="2E6")?prod(w(b),w(d),w(b)):prod(w(b),w(d));
  const v=conj(xs[0],u);
  assert(commute(v,c4));
  assert(tests.some(t=>!commute(mul(v,z),t)));
}

for(const tag of ["G2","3D4"]){
  const {i0,J,R,w,prod,conj,rank3,invariant,mul,eq,commute}=chart(tag,4);
  // In G2 notation the short root orthogonal to the long simple root
  // is obtained from the short simple root by long, then short reflection.
  const U=[i0], g=invariant(prod(w(U),w(J)),4);
  const xs=[R(U,1,1),R(U,1,2),conj(R(J),g)].map(x=>invariant(x,4));
  const tests=[R(U,-1),R(J,-1),conj(R(J,-1),g)].map(x=>invariant(x,4));
  console.log(tag,"rational over F4; witnesses",rank3(xs,tests).join(","));
  const h=prod(w(J),w(U)), c4=mul(R(U),conj(R(U),w(J)));
  const z=conj(R(U),h),v=conj(R(U,1,2),h);
  assert(eq(mul(c4,c4),z)&&commute(v,c4));
  assert(!commute(mul(v,z),R(U,-1)));
  const W=t=>prod(R(U,1,t),R(U,-1,t===2?3:1),R(U,1,t));
  const T=mul(W(2),W(1));
  assert(eq(conj(R(U),T),R(U,1,2)));
}

{
  const {x,invariant,prod,comm,rank3,tab,eq,mul,pow,conj}=chart("3D4",8);
  const root=(a,s)=>invariant(prod(x(3,s,a),x(1,s,tab[a][a]),x(0,s,tab[tab[a][a]][tab[a][a]])),2);
  const w=a=>prod(root(a,1),root(tab[a].indexOf(1),-1),root(a,1));
  const T=invariant(prod(w(2),w(1)),2);
  const xs=[1,2,4].map(a=>comm(root(a,1),T));
  const tests=[1,2,4].map(a=>comm(root(a,-1),T));
  console.log("3D4 rational over F8 with graph-Frobenius at q=2; witnesses",rank3(xs,tests).join(","));
  for(const s of [1,-1]){
    const comms=Array.from({length:8},(_,v)=>comm(root(v,s),T));
    for(let t=0;t<8;t++)assert(comms.some(u=>eq(u,root(t,s))));
  }
  const orbit=Array.from({length:7},(_,k)=>conj(root(1,1),pow(T,k)));
  for(let t=1;t<8;t++)assert(orbit.some(u=>eq(u,root(t,1))));
}
console.log("Seven integral exceptional rows: lift tests passed");
