// Bounded numerical checks on the J4 matrix image. Node 22 or later.
// Sources, numerical transcription, changes and licences are in ../J4.md.
import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
const json=path=>JSON.parse(readFileSync(new URL(path,import.meta.url),'utf8'));
const d=json('./certificate.json');
const range=n=>Array.from({length:n},(_,i)=>i);
const eq=(x,y)=>x.length===y.length&&x.every((v,j)=>v===y[j]);
const eye=Uint16Array.from(range(12),i=>1<<i);
const dec=s=>{
  assert.match(s,/^[\da-f]{36}$/);
  return Uint16Array.from(range(12),i=>parseInt(s.slice(33-3*i,36-3*i),16));
};
const enc=A=>Array.from(A,n=>n.toString(16).padStart(3,'0')).reverse().join('');
function row(x,A){
  let y=0;
  for(;x;x&=x-1)y^=A[31-Math.clz32(x&-x)];
  return y;
}
function col(A,x){
  let y=0;
  for(let i=0;i<12;i++){
    let v=A[i]&x;
    v^=v>>8;v^=v>>4;v^=v>>2;v^=v>>1;
    y|=(v&1)<<i;
  }
  return y;
}
function mul(A,B){const C=new Uint16Array(12);for(let i=0;i<12;i++)C[i]=row(A[i],B);return C;}
function inv(A){
  const x=A.slice(),y=eye.slice();
  for(let i=0;i<12;i++){
    let j=i;
    while(j<12&&!(x[j]&eye[i]))j++;
    assert(j<12);
    for(const z of [x,y])[z[i],z[j]]=[z[j],z[i]];
    for(let h=0;h<12;h++)if(h!==i&&(x[h]&eye[i])){x[h]^=x[i];y[h]^=y[i];}
  }
  assert(eq(x,eye)&&eq(mul(A,y),eye));
  return y;
}
const abc=d.g.map(dec);
assert.equal(abc.length,3);
abc.forEach(inv);
assert.equal(d.edges.length,61);
assert.deepEqual(d.h.map(h=>h.length),[3,9,5,6,6,4]);
assert.equal(d.sylow.length,6);
const P0=d.plane;
const plane=(P,A)=>P.map(x=>row(x,A)).sort((a,b)=>a-b);
const pkey=P=>P[0]+4096*P[1];
function orbit(first,gg,op,key=x=>x){
  const xs=[first],seen=new Set([key(first)]);
  for(const x of xs)for(const a of gg){
    const y=op(x,a),k=key(y);
    if(!seen.has(k)){seen.add(k);xs.push(y);assert(xs.length<=20000);}
  }
  return xs;
}

// Binary matrices in degree 112. Four low-first 32-bit chunks per row.
const I=new Uint32Array(448);
for(let i=0;i<112;i++)I[4*i+(i>>5)]=1<<(i&31);
function binary(s){
  const b=Buffer.from(s,'base64');
  assert.equal(b.toString('base64'),s);assert.equal(b.length,1568);
  const a=I.slice();
  for(let i=0;i<112;i++){
    for(let j=0;j<3;j++)a[4*i+j]=b.readUInt32LE(14*i+4*j);
    a[4*i+3]=b.readUInt16LE(14*i+12);
  }
  return a;
}
function big(A,B){
  const C=new Uint32Array(448);
  for(let i=0;i<448;i+=4){
    let a=0,b=0,c=0,d=0;
    for(let j=0;j<4;j++)for(let v=A[i+j];v;v&=v-1){
      const k=(j*32+31-Math.clz32(v&-v))*4;
      a^=B[k];b^=B[k+1];c^=B[k+2];d^=B[k+3];
    }
    C[i]=a;C[i+1]=b;C[i+2]=c;C[i+3]=d;
  }
  return C;
}
const prod=(...v)=>v.reduce(big);
function inverse(A){
  const X=A.slice(),Y=I.slice();
  for(let j=0;j<112;j++){
    const c=j>>5,b=1<<(j&31),r=4*j;
    let t=r;
    while(t<448&&!(X[t+c]&b))t+=4;
    assert(t<448);
    for(const Z of [X,Y])for(let k=0;k<4;k++){
      const q=Z[t+k];Z[t+k]=Z[r+k];Z[r+k]=q;
    }
    for(let i=0;i<448;i+=4)if(i!==r&&(X[i+c]&b))
      for(let k=0;k<4;k++){X[i+k]^=X[r+k];Y[i+k]^=Y[r+k];}
  }
  assert(eq(X,I)&&eq(big(A,Y),I));return Y;
}
const tuple=json('../../../B5/eights.json').J4;
const rels=json('../../../Shared/catalogue_data/words.json').rows.find(v=>v.name==='J4');
assert(tuple.n===112&&tuple.p===2&&tuple.out.length===3);
assert(rels.generators===3&&rels.words.length===12);
const [X,Y,T]=tuple.out.map(binary);
const letters=[X,inverse(X),Y,inverse(Y),T,inverse(T)];
assert(!eq(X,I));
for(const w of rels.words){
  assert(w.every(c=>Number.isInteger(c)&&0<=c&&c<6));
  assert(eq(prod(...w.map(c=>letters[c])),I));
}
const D0=big(Y,X),D1=prod(D0,D0,D0,D0,inverse(Y),X);
const Z0=prod(Y,inverse(D1),T,D1),Z=prod(Z0,Z0,Z0);
assert(eq(big(T,T),I)&&eq(big(Z,Z),I));
const lifts=[X,Y,Z];
const lifted=new WeakMap();
lifted.set(eye,I);
abc.forEach((a,j)=>lifted.set(a,lifts[j]));
function liftOrbit(o){
  for(const x of o.todo){
    const v=o[x];
    v.hi=v.p?big(v.p.hi,lifted.get(v.g)):I;
    v.ii=v.p?big(inverseGenerator(v.g),v.p.ii):I;
  }
}
const inverseMap=new WeakMap();
function inverseGenerator(a){
  if(!inverseMap.has(a))inverseMap.set(a,inverse(lifted.get(a)));
  return inverseMap.get(a);
}
// Reused right factors use a table of the 16 combinations of each four rows.
const fast=new WeakMap();
function prep(B){
  const D=new Uint32Array(28*16*4);
  for(let r=0;r<28;r++)for(let k=1;k<16;k++){
    const t=(16*r+k)*4,p=(16*r+(k&(k-1)))*4,j=(4*r+31-Math.clz32(k&-k))*4;
    for(let l=0;l<4;l++)D[t+l]=D[p+l]^B[j+l];
  }
  fast.set(B,D);
}
function quick(A,B){
  const D=fast.get(B);
  if(!D)return big(A,B);
  const C=new Uint32Array(448);
  for(let i=0;i<448;i+=4){
    let a=0,b=0,c=0,d=0;
    for(let j=0;j<4;j++){
      let v=A[i+j];
      for(let u=j*512;v;u+=64,v>>>=4){
        const k=u+4*(v&15);
        a^=D[k];b^=D[k+1];c^=D[k+2];d^=D[k+3];
      }
    }
    C[i]=a;C[i+1]=b;C[i+2]=c;C[i+3]=d;
  }
  return C;
}
function checkProduct(v,a,r,parts){
  let t=quick(quick(v.hi,lifted.get(a)),r.ii);
  for(const x of parts)t=quick(t,x.ii);
  return t;
}

// Strong generator lists, by first moved row. The final pass traverses
// every orbit edge. An element outside the listed orbit causes a restart.
function chain(gens,high=false){
  const base=Array.from(eye);
  const levels=base.map(()=>[]),orbits=base.map(()=>[]);
  function add(a){
    for(let i=0;i<base.length;i++){
      levels[i].push(a);
      if(row(base[i],a)!==base[i])return;
    }
    assert(eq(a,eye));
  }
  gens.forEach(add);
  function strip(x,start=0,parts=null){
    for(let i=start;i<base.length;i++){
      const y=row(base[i],x);
      if(y===base[i])continue;
      if(!orbits[i][y])return x;
      const r=orbits[i][y];
      if(parts)parts.push(r);
      x=mul(x,r.inv);
    }
    assert(eq(x,eye));return null;
  }
  for(let pass=0;pass<120;pass++){
    for(let i=0;i<base.length;i++){
      const seen=orbits[i]=[];
      seen[base[i]]={m:eye,inv:eye};
      const todo=seen.todo=[base[i]];
      for(const x of todo)for(const a of levels[i]){
        const y=row(x,a);
        if(!seen[y]){
          const m=mul(seen[x].m,a);
          seen[y]={m,inv:inv(m),p:seen[x],g:a};
          todo.push(y);
        }
      }
    }
    let residue=null,edges=0;
    outer:for(let i=0;i<base.length;i++){
      const o=orbits[i];
      for(const v of o)if(v)for(const a of levels[i]){
        const x=mul(v.m,a),r=o[row(base[i],x)];
        const s=strip(mul(x,r.inv),i+1);edges++;
        if(s){
          if(high){
            orbits.forEach(liftOrbit);
            const parts=[];
            assert(eq(strip(mul(x,r.inv),i+1,parts),s));
            lifted.set(s,checkProduct(v,a,r,parts));
          }
          residue=s;break outer;
        }
      }
    }
    if(!residue){
      const sizes=orbits.map(o=>o.filter(Boolean).length),order=sizes.reduce((a,b)=>a*b,1);
      assert(Number.isSafeInteger(order));
      if(high){
        orbits.forEach(liftOrbit);
        levels[0].forEach(a=>prep(lifted.get(a)));
        for(const o of orbits)for(const v of o)if(v)prep(v.ii);
        for(let i=0;i<base.length;i++)for(const v of orbits[i])if(v)for(const a of levels[i]){
          const x=mul(v.m,a),r=orbits[i][row(base[i],x)],parts=[];
          assert.equal(strip(mul(x,r.inv),i+1,parts),null);
          assert(eq(checkProduct(v,a,r,parts),I),'inconsistent lift');
        }
      }
      return {order,sizes,pass,levels,orbits,strip,edges,base};
    }
    add(residue);
  }
  throw Error('chain cap');
}
const K=chain(abc,true);
assert.equal(K.order,501397585920);
console.log('K chain',K.sizes.join(' '),'order',K.order,'paired edges',K.edges);

function checked(a){assert.equal(K.strip(a),null);return a;}
function lift(a){
  const parts=[];
  assert.equal(K.strip(a,0,parts),null);
  return prod(I,...parts.reverse().map(t=>t.hi));
}
function trans(j){
  const A=eye.slice();
  for(let i=0;i<11;i++)if(j&eye[i])A[i]|=2048;
  return A;
}
const U=range(11).map(i=>lift(trans(1<<i)));
const key112=A=>A.slice(0,8).join(',');
const translations=[I];
for(const g of U)translations.push(...translations.map(a=>big(a,g)));
const trMap=new Map(translations.map((a,i)=>[key112(a),i]));
assert.equal(trMap.size,2048);
function off(A){
  const i=trMap.get(key112(A));
  return i!==undefined&&eq(A,translations[i])?i:-1;
}
// Membership in the large copy of K. Full comparison after the lookup.
function local(A){
  const B=inverse(A),W=eye.slice();W.fill(0,0,11);
  for(let i=0;i<11;i++){
    const j=off(prod(A,U[i],B));
    if(j<0)return false;
    for(let k=0;k<11;k++)if(j&eye[k])W[k]|=eye[i];
  }
  if(K.strip(W))return false;
  return off(big(A,lift(inv(W))))>=0;
}
assert(abc.every(x=>x[11]===2048));
assert(lifts.every(local)&&!local(T));
const H=[abc,...d.h.map(h=>h.map(x=>checked(dec(x))))],w=[I],seeds=range(7).map(()=>[]);
assert.equal(H.length,7);
for(const [i,j,u,v] of d.edges){
  assert(range(7).includes(i)&&range(7).includes(j)&&w[i]);
  const r=checked(dec(u)),h=checked(dec(v)),b=mul(r,inv(h));
  const f=prod(w[i],lift(inv(r)),T,lift(b));
  if(!w[j]){assert.equal(j,w.length);w.push(f);}
  assert(local(big(f,inverse(w[j]))),'bad seed '+i+'-'+j);
  seeds[i].push([plane(P0,r),j]);
  seeds[j].push([plane(P0,b),i]);
}
assert.equal(w.length,7);assert(eq(w[1],T));
const limits=H.map((gens,i)=>{
  for(const h of gens)assert(local(prod(w[i],lift(h),inverse(w[i]))),'bad stabilizer '+i);
  return i?chain(gens).order:K.order;
});
console.log('stabilizers',limits.join(' '),'checked seeds',d.edges.length);
assert.deepEqual(P0,[447,751,848]);
const vertices=orbit(P0,abc,plane,pkey),V=new Set(vertices.map(pkey)),n=vertices.length;
assert.equal(n,15180);
assert(H[1].every(x=>eq(plane(P0,x),P0)));
assert.equal(limits[1]*n,K.order);
function partition(pairs,i){
  const to=new Map(),a=Array(7).fill(0);
  for(const [P,j] of pairs){
    let l=pkey(P);
    if(to.has(l)){assert.equal(to.get(l),j);continue;}
    for(let Q of orbit(P,H[i],plane,pkey)){
      const k=pkey(Q);
      assert(V.has(k)&&!to.has(k));
      to.set(k,j);a[j]++;
    }
  }
  assert.equal(to.size,n,'uncovered plane');
  return a;
}
const table=seeds.map(partition);
console.log('edge counts');
for(const r of table)console.log(r.join(' '));
const masses=limits.map(l=>{assert.equal(K.order%l,0);return K.order/l;});
function balance(A){
  for(const i of range(7))for(const j of range(7))
    assert.equal(BigInt(masses[i])*BigInt(A[i][j]),BigInt(masses[j])*BigInt(A[j][i]),'balance');
}
balance(table);
const total=masses.reduce((x,y)=>x+y,0);
assert.equal(total,173067389);
console.log('stationary weights',masses.join(' '),'sum',total);

// A Sylow of the linear part and the characteristic translation subgroup.
const P=d.sylow.map(x=>checked(dec(x)));
assert(P.every(a=>a[11]===2048&&a.slice(0,11).every(y=>y<2048)));
const nonzero=range(2048).slice(1);
const fixed=nonzero.filter(x=>P.every(y=>col(y,x)===x));
assert.deepEqual(fixed,[1232]);
assert(eq(big(T,translations[1232]),big(translations[1232],T)));

// Write Q for the group generated by P. Multiplication by each generator
// supplies a column of its table. Other columns follow by induction on words.
const Q=[eye],back=[null],right=[],index=new Map([[enc(eye),0]]);
for(let i=0;i<Q.length;i++){
  right.push(P.map((g,j)=>{
    const a=mul(Q[i],g),k=enc(a);
    if(!index.has(k)){
      assert(Q.length<1024);
      index.set(k,Q.length);Q.push(a);back.push([i,j]);
    }
    return index.get(k);
  }));
}
assert.equal(Q.length,1024);assert.equal((K.order/2048/1024)%2,1);
const tab=Q.map((_,i)=>{
  const r=new Uint16Array(Q.length);
  r[0]=i;
  for(let j=1;j<Q.length;j++){
    const [k,h]=back[j];
    r[j]=right[r[k]][h];
  }
  return r;
});
const names=range(Q.length),opp=tab.map(r=>r.indexOf(0));
assert(opp.every(x=>x>=0));
const invs=names.filter(i=>i&&opp[i]===i);
const tests=invs.map(x=>right[0].map(y=>tab[tab[tab[opp[y]][x]][y]][x]));
const todo=[[0]],seen=new Set(['0']),counts={};
for(const A of todo){
  const cent=nonzero.filter(y=>A.every(x=>col(Q[x],y)===y)).length+1;
  const label=[A.length,cent].join('/');
  counts[label]=(counts[label]??0)+1;
  if(A.length>1)assert(A.length*cent<2048);
  const S=new Set(A);
  for(let j=0;j<invs.length;j++){
    const x=invs[j];
    if(S.has(x)||!tests[j].every(z=>S.has(z))||!A.every(a=>tab[x][a]===tab[a][x]))continue;
    const A1=A.concat(A.map(a=>tab[a][x])).sort((u,v)=>u-v);
    const label=A1.join(',');
    if(!seen.has(label)){seen.add(label);todo.push(A1);assert(todo.length<=10000);}
  }
}
console.log('linear Sylow',Q.length,'nonzero fixed columns',fixed.join(' '));
console.log('normal elementary subgroups by order/fixed space size',counts);
// Negative and redundant checks. None is used to infer the order.
for(const a of K.levels[0])assert(eq(quick(T,lifted.get(a)),big(T,lifted.get(a))));
for(const o of K.orbits)for(const v of o)if(v)assert(eq(quick(Y,v.ii),big(Y,v.ii)));
const bad=[I,I,...letters.slice(2)];
assert(rels.words.some(w=>!eq(prod(...w.map(c=>bad[c])),I)));
const fake=translations[42].slice();
fake[9]^=1;
assert.equal(key112(fake),key112(translations[42]));
assert.equal(off(fake),-1);
assert.throws(()=>partition([],0),/uncovered plane/);
const wrong=table.map(r=>r.slice());
wrong[1][0]--;wrong[1][1]++;
assert.throws(()=>balance(wrong),/balance/);
assert.equal(abc.some(a=>!eq(plane(P0,a),P0)),true);
assert(nonzero.some(x=>!eq(big(T,translations[x]),big(translations[x],T))));
console.log('Rejected changed image, false translation, missing seed, wrong balanced count,');
console.log('  extra plane stabilizer and unrestricted translation centralization');
console.log('J4 odd-index and characteristic normalizer tests passed');
