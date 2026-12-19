// Small fixed group calculations for the Suzuki and odd Ree exclusions.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const {G2}=JSON.parse(readFileSync(new URL('./half-data.json',import.meta.url)));
const seq=(n,f)=>Array.from({length:n},(_,i)=>f(i));
const range=n=>seq(n,i=>i);

function field(p) {
  const q=p**3,F=range(q);
  const poly=a=>seq(3,i=>Math.floor(a/p**i)%p);
  const val=v=>v.reduce((s,x,i)=>s+p**i*(x%p),0);
  const add=F.map(a=>F.map(b=>val(poly(a).map((x,i)=>x+poly(b)[i]))));
  const mul=F.map(a=>F.map(b=>{
    const c=[0,0,0,0,0];
    for(const i of range(3))for(const j of range(3))c[i+j]+=poly(a)[i]*poly(b)[j];
    // X^3=X+1 in both fields.
    for(const j of [4,3]){const k=c.pop();c[j-2]+=k;c[j-3]+=k;}
    return val(c);
  }));
  const sum=(...xs)=>xs.reduce((a,b)=>add[a][b],0);
  const prod=(...xs)=>xs.reduce((a,b)=>mul[a][b],1);
  const exp=(a,k)=>k===0?1:prod(a,exp(a,k-1));
  const inv=a=>exp(a,q-2);
  assert(F.slice(1).every(a=>prod(a,inv(a))===1));
  return {q,F,sum,prod,exp,inv};
}
function matrices(n,f) {
  const {sum,prod}=f;
  const matrix=g=>seq(n,i=>seq(n,j=>g(i,j)));
  const diag=xs=>matrix((i,j)=>i===j?xs[i]:0);
  const I=diag(range(n).map(()=>1));
  const times=(...M)=>M.reduce((A,B)=>matrix((i,j)=>sum(...seq(n,k=>prod(A[i][k],B[k][j])))));
  const power=(A,n)=>n===0?I:times(A,power(A,n-1));
  const equal=(A,B)=>assert.deepEqual(A,B);
  return {matrix,diag,I,times,power,equal};
}
function suzuki() {
  const f=field(2),{q,F,sum,prod,exp,inv}=f;
  const {matrix,diag,I,times,power,equal}=matrices(4,f);
  const U=(a,b)=>[
    [1,a,b,sum(exp(a,6),prod(a,b),exp(b,4))],
    [0,1,exp(a,4),sum(exp(a,5),b)],[0,0,1,a],[0,0,0,1]
  ];
  const D=x=>diag([exp(x,3),exp(x,2),exp(inv(x),2),exp(inv(x),3)]);
  const J=matrix((i,j)=>+(i+j===3));
  const P=[[0,1],[0,2],[1,3],[2,3]];
  function fixed(A) {
    equal(times(matrix((i,j)=>A[j][i]),J,A),J);
    const m=([i,j],[k,l])=>sum(prod(A[i][k],A[j][l]),prod(A[i][l],A[j][k]));
    equal(matrix((i,j)=>m(P[i],P[j])),matrix((i,j)=>exp(A[i][j],4)));
  }
  fixed(J);for(const x of F.slice(1))fixed(D(x));
  for(const a of F)for(const b of F) {
    const A=U(a,b);fixed(A);
    equal(power(A,2),U(0,exp(a,5)));
    for(const x of F.slice(1))equal(times(D(x),A,D(inv(x))),U(prod(x,a),prod(exp(x,5),b)));
    for(const c of F)for(const d of F)equal(times(A,U(c,d)),U(sum(a,c),sum(b,d,prod(a,exp(c,4)))));
  }
  const e=U(0,1),S=[];
  for(const b of F.slice(1)){
    const g=times(e,J,U(0,b),J);
    if(JSON.stringify(power(g,13))!==JSON.stringify(I))continue;
    assert.notDeepEqual(g,I);equal(times(e,g,e),power(g,12));S.push(b);
  }
  assert(S.length);
  console.log('Suzuki',q,'all Sylow products and diagonal actions, inverted C13 at b =',S);
}
function ree() {
  const f=field(3),{q,F,sum,prod,exp,inv}=f;
  const {matrix,diag,I,times,power,equal}=matrices(7,f);
  const letter=(i,s,t)=>{
    const M=G2.roots.find(([z,j])=>z===s&&j===i);
    const A=matrix(()=>0);
    M.slice(2).forEach((L,k)=>{for(const [a,b,c] of L)A[a][b]=sum(A[a][b],prod((c+3)%3,exp(t,k)));});
    return A;
  };
  const w=(i,t)=>times(letter(i,1,t),letter(i,-1,prod(2,inv(t))),letter(i,1,t));
  const h=(i,t)=>times(w(i,t),w(i,2));
  const W=power(times(w(0,1),w(1,1)),3);
  equal(W,power(times(w(1,1),w(0,1)),3));equal(power(W,2),I);
  const J=x=>times(h(0,x),h(1,exp(x,9)));
  for(const c of F.slice(1)) {
    for(const i of [0,1])equal(h(i,c),diag(G2.weights.map(v=>exp(c,(v[i]+26)%26))));
    equal(times(W,J(c),W),J(inv(c)));
  }
  const X=(a,s=1)=>times(w(1,1),letter(0,s,a),w(1,2));
  const Y=(b,s=1)=>times(w(0,1),letter(1,s,b),w(0,2));
  const U=(a,s=1)=>times(X(a,s),Y(exp(a,9),s));
  const c=F.slice(1).find(x=>new Set(seq(26,i=>exp(x,i))).size===26);
  assert.equal(new Set(seq(26,i=>exp(c,16*i))).size,13);
  const V=U(1,-1);
  const plus=F.map(a=>U(a));
  for(const a of F) {
    equal(times(J(c),plus[a],J(inv(c))),U(prod(exp(c,8),a)));
    for(const b of F)equal(times(plus[a],plus[b]),plus[sum(a,b)]);
  }
  for(const a of [0,1,2])for(const b of [0,1,2]){
    const M=times(X(a),Y(b));equal(M,times(Y(b),X(a)));
    assert.equal(sum(times(M,V)[3][1],prod(2,times(V,M)[3][1])),a);
  }
  console.log('Ree G2',q,'all root subgroup products, longest element, scalar order 13');
}
suzuki();
ree();
