// Tests of the explicit pairs in Generators §2–5. No group library required.
import assert from "node:assert/strict";
const range=n=>Array.from({length:n},(_,i)=>i);
function field(p,d){
  const q=p**d, all=range(q);
  // x^2=d0*x+c0, with an irreducible quadratic when d=2.
  const d0=p===2?1:0;
  const c0=range(p).find(c=>range(p).every(x=>x*x%p!==(d0*x+c)%p))??0;
  assert(d===1||c0);
  const add=all.map(a=>all.map(b=>(a%p+b%p)%p+p*((Math.floor(a/p)+Math.floor(b/p))%p)));
  const mul=all.map(a=>all.map(b=>{
    const A=Math.floor(a/p),B=Math.floor(b/p),x=a%p,y=b%p;
    return (x*y+c0*A*B)%p + p*((x*B+y*A+d0*A*B)%p);
  }));
  const inv=all.map(a=>mul[a].indexOf(1)),neg=all.map(a=>add[a].indexOf(0));
  const pow=(a,e)=>{let t=1;for(let i=0;i<e;i++)t=mul[t][a];return t;};
  const lambda=all.slice(1).find(a=>new Set(range(q-1).map(i=>pow(a,i))).size===q-1);
  assert(lambda);
  const bar=all.map(x=>pow(x,p));
  return {q,all,add,mul,inv,neg,lambda,bar};
}

let extractions=0,commutators=0;
function run(tag,n,p,full=0){
  const unit=tag==="U",sp=tag==="C",linear=tag==="A",odd=unit&&n%2===1;
  const {q,all,add,mul,inv,neg,lambda,bar}=field(p,sp?1:2);
  const m=linear?n:Math.floor(n/2),pos=range(m).map(i=>i+1);
  const labels=linear?pos:pos.concat(pos.map(i=>-i),odd?[0]:[]);
  const idx=i=>{const k=labels.indexOf(i);assert(k>=0);return k;};
  const alloc=()=>new Uint8Array(n*n);
  const put=(M,i,j,t)=>{assert(t>=0&&t<q);M[idx(i)*n+idx(j)]=t;};
  const diag=f=>{const M=alloc();for(const j of labels)put(M,j,j,f(j));return M;};
  const I=diag(()=>1);
  const prod=(A,B)=>{
    const M=alloc();
    for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(A[i*n+j]){
      const r=mul[A[i*n+j]];
      for(let k=0;k<n;k++)M[i*n+k]=add[M[i*n+k]][r[B[j*n+k]]];
    }
    return M;
  };
  const product=(...a)=>a.reduce(prod,I);
  const inverse=A=>{
    const B=A.slice(),C=I.slice();
    for(let j=0;j<n;j++){
      const k=range(n).find(i=>i>=j&&B[i*n+j]);assert(k!==undefined);
      const t=inv[B[k*n+j]];
      for(const M of [B,C])for(let a=0;a<n;a++){
        const u=M[j*n+a],v=M[k*n+a];
        M[k*n+a]=u;M[j*n+a]=mul[t][v];
      }
      for(let i=0;i<n;i++)if(i!==j){
        const z=neg[B[i*n+j]];
        for(const M of [B,C])for(let a=0;a<n;a++)
          M[i*n+a]=add[M[i*n+a]][mul[z][M[j*n+a]]];
      }
    }
    assert.deepEqual(prod(A,C),I);return C;
  };
  const bracket=(a,b)=>product(inverse(a),inverse(b),a,b);
  const x=(i,j,t)=>{
    const A=I.slice();put(A,i,j,t);
    if(!linear)put(A,-j,-i,unit?neg[bar[t]]:i*j>0?neg[t]:t);
    return A;
  };
  const L=(i,t)=>{const A=I.slice();put(A,i,-i,t);return A;};
  const bFor=a=>all.find(t=>add[t][bar[t]]===neg[mul[a][bar[a]]]);
  const U=(i,a,b=bFor(a))=>{const A=I.slice();
    put(A,i,0,a);put(A,0,-i,neg[bar[a]]);put(A,i,-i,b);return A;
  };
  const w=alloc();
  if(linear)labels.forEach((j,k)=>put(w,labels[(k+1)%n],j,k===n-1&&n%2===0?neg[1]:1));
  else{
    const z=unit?all.find(t=>t&&add[t][bar[t]]===0):neg[1];
    for(const j of pos){
      put(w,j<m?j+1:-1,j,j<m?1:neg[inv[z]]);
      put(w,j<m?-j-1:1,-j,j<m?1:z);
    }
    if(odd)put(w,0,0,1);
  }
  const h=diag(j=>{
    if(unit&&m===1)return j===1?lambda:j===0?mul[bar[lambda]][inv[lambda]]:inv[bar[lambda]];
    const a=Math.abs(j)===1?lambda:Math.abs(j)===2&&!sp?inv[lambda]:1;
    return j>=0?a:inv[bar[a]];
  });
  const j0=m===1?1:2,u=odd?U(j0,1):x(1,2,1),g=prod(u,w);
  if(!linear){
    const form=alloc();
    for(const i of labels)put(form,i,-i,sp&&i<0?neg[1]:1);
    for(const M of [w,h,u,g]){
      const star=M.map((_,z)=>bar[M[(z%n)*n+Math.floor(z/n)]]);
      assert.deepEqual(product(star,form,M),form);
    }
  }
  const z=prod(prod(g,h),inverse(g));
  const root=product(h,z,inverse(h),inverse(z));
  const old=odd?idx(j0)*n+idx(0):1;
  const orbit=[],hh=inverse(h);let v=root;
  for(let i=0;i<q-1;i++){
    const a=v[old];
    assert(a);
    assert.deepEqual(v,odd?U(j0,a,v[idx(j0)*n+idx(-j0)]):x(1,2,a));
    orbit.push(a);v=product(h,v,hh);
  }
  const span=new Set([0]);for(const s of span)for(const a of orbit)span.add(add[s][a]);
  assert.equal(span.size,q);extractions++;
  if(!linear&&m>1)for(const a of all.slice(0,10))for(const b of all.slice(0,10)){
    const r=mul[a][b],c=unit?add[r][neg[bar[r]]]:add[r][r];
    assert.deepEqual(bracket(x(1,2,a),x(2,-1,b)),L(1,c));
    if(odd)assert.deepEqual(bracket(U(1,a),U(2,b)),x(1,-2,neg[mul[a][bar[b]]]));
    commutators+=1+Number(odd);
  }
  if(full){
    const key=A=>Buffer.from(A).toString("hex"),seen=new Set([key(I)]),queue=[I];
    for(const a of queue)for(const b of [g,h]){
      const v=prod(a,b),k=key(v);if(!seen.has(k)){seen.add(k);queue.push(v);assert(queue.length<=full);}
    }
    assert.equal(queue.length,full);
    console.log(tag,n,"base",p,"generated",queue.length);
  }
}
for(const p of [2,3,5,7,11]){
  for(const n of [2,3,4,5,6])run("A",n,p,p===2&&n===3?60480:0);
  for(const n of [3,4,5,6,7,8])if(p>2||n>3)run("U",n,p,n===3&&p===3?6048:n===4&&p===2?25920:0);
  if(p>2)for(const n of [6,8,10])run("C",n,p);
}
console.log("Matrix extractions and commutators",{extractions,commutators});
