// Deterministic tests used in ONan.md. Only the literal relators and the
// seven supplied ternary matrices from actor-data.mjs are external inputs.
import {checked,key,range} from './actor-data.mjs';
import assert from 'node:assert/strict';
const {n,id,gens:G,eq,mul,pow,word,inverse}=checked(14);
const tr=x=>Uint8Array.from(range(n*n),i=>x[(i%n)*n+Math.floor(i/n)]);
const dot=(x,y)=>x.reduce((s,a,i)=>s+a*y[i],0)%3;
function act(x,v) {
  const y=new Uint8Array(n);
  for (let i=0;i<n;i++) {
    let s=0;
    for (let j=0;j<n;j++) s+=x[i*n+j]*v[j];
    y[i]=s%3;
  }
  return y;
}
function normalized(x) {
  const z=x.find(i=>i);
  assert(z);
  return x.map(a=>a*z%3);
}
function fixedLine(M) {
  const V=range(n).map(i=>id.slice(n*i,n*(i+1)));
  for (const x of M) for (let i=0;i<n;i++) {
    const w=x.subarray(n*i,n*(i+1));
    const c=V.map(v=>(dot(w,v)+2*v[i])%3);
    const k=c.findIndex(z=>z);
    if (k<0) continue;
    for (let j=0;j<V.length;j++) if (j!==k && c[j]) {
      const t=2*c[k]*c[j];
      for (let h=0;h<n;h++) V[j][h]=(V[j][h]+t*V[k][h])%3;
    }
    V.splice(k,1);
  }
  assert.equal(V.length,1);
  return V[0];
}
const ms=['ab','bc','cd','de','ef'].map(word);
const v=fixedLine(ms), u=fixedLine(ms.map(tr));
function form() {
  // Simultaneous elimination of pairs of columns. Only the equations
  // checked at the end will be used.
  const dual=G.map(x=>tr(inverse(x))), X=[],Y=[], pivots=[];
  function add(x,y) {
    const r=x.slice(),s=y.slice();
    for (let j=0;j<n;j++) if (r[j]) {
      if (!X[j]) {
        const a=r[j];
        X[j]=r.map(t=>a*t%3); Y[j]=s.map(t=>a*t%3);
        pivots.push(j); return;
      }
      const b=2*r[j];
      for (let i=0;i<n;i++) {
        r[i]=(r[i]+b*X[j][i])%3;
        s[i]=(s[i]+b*Y[j][i])%3;
      }
    }
  }
  add(v,u);
  for (const j of pivots) for (let k=0;k<G.length;k++)
    add(act(G[k],X[j]),act(dual[k],Y[j]));
  assert.equal(pivots.length,n);
  for (let j=n-1;j>=0;j--) for (let k=j+1;k<n;k++) if (X[j][k])
    for (let i=0;i<n;i++) Y[j][i]=(Y[j][i]+2*X[j][k]*Y[k][i])%3;
  const F=tr(Uint8Array.from(Y.flatMap(w=>Array.from(w))));
  inverse(F);
  assert(eq(tr(F),F) && G.every(g=>eq(mul(tr(g),mul(F,g)),F)));
  assert(eq(act(F,v),u) && dot(u,v)===2);
  return F;
}
const F=form();

// Ternary projective orbit. Blocks of six input coordinates have at
// most 729 values. Contributions are reduced before storage. A single
// byte receives at most 26*2, so the parallel sums have no carries.
function orbit() {
  const size=122760, w=Math.ceil(n/4), k=Math.ceil(n/6), N=729;
  assert.equal(new Uint8Array(Uint32Array.of(1).buffer)[0],1);
  function table(x) {
    const T=new Uint32Array(N*k*w);
    for (let h=0;h<k;h++) for (let c=1;c<N;c++) {
      let cp=c, q=0;
      while (cp%3===0) { cp/=3; q++; }
      const l=h*6+q;
      if (l>=n) continue;
      const o=(h*N+c)*w, m=o-3**q*w;
      for (let j=0;j<n;j++) {
        const z=(j%4)*8, b=j>>2;
        T[o+b]|=((x[j*n+l]+(T[m+b]>>>z&255))%3)<<z;
      }
    }
    return T;
  }
  const T=G.map(table), map=new Map(), V=[];
  const P=G.map(()=>new Uint32Array(size));
  function add(x) {
    const tag=key(x);
    if (!map.has(tag)) {
      assert(V.length<size);
      map.set(tag,V.length);
      V.push(x);
    }
    return map.get(tag);
  }
  const cols=new Uint32Array(k), sums=new Uint32Array(w);
  const bytes=new Uint8Array(sums.buffer,0,n);
  add(normalized(v));
  for (let i=0;i<V.length;i++) {
    const x=V[i];
    for (let h=0;h<k;h++) {
      let c=0;
      for (let j=Math.min(n,(h+1)*6)-1;j>=h*6;j--) c=3*c+x[j];
      cols[h]=(h*N+c)*w;
    }
    for (let a=0;a<G.length;a++) {
      sums.fill(0);
      for (let h=0;h<k;h++) {
        const b=cols[h];
        for (let j=0;j<w;j++) sums[j]+=T[a][b+j];
      }
      P[a][i]=add(normalized(bytes.map(c=>c%3)));
    }
  }
  assert.equal(V.length,size);
  assert(P.every(g=>new Set(g).size===size));
  return {P,V,map,size};
}
const {P,V,map,size}=orbit();
const PP=P.map(g=>{
  const h=new Uint32Array(size);
  for (let i=0;i<size;i++) h[g[i]]=i;
  return h;
});
const parent=new Int32Array(size).fill(-1), edge=new Int32Array(size);
parent[0]=0;
const all=[0];
for (const i of all) for (let a=0;a<G.length;a++) {
  const j=P[a][i];
  if (parent[j]<0) { parent[j]=i; edge[j]=a; all.push(j); }
}
assert.equal(all.length,size);
function colorsFrom(i,ix) {
  const t=ix.slice();
  while (i) {
    const g=PP[edge[i]];
    for (let j=0;j<t.length;j++) t[j]=g[t[j]];
    i=parent[i];
  }
  return t.map(j=>colors[j]);
}
const val=act(F,V[0]), perp=V.map(x=>!dot(val,x));
const colors=new Int8Array(size).fill(-1);
const records=[];
for (let i=0;i<size;i++) if (colors[i]<0) {
  const b=act(F,V[i]);
  const common=V.reduce((s,x,k)=>s+Number(perp[k] && !dot(b,x)),0);
  const col=[70623,40662,40545,40830].indexOf(common);
  assert(col>=0);
  colors[i]=col;
  const A=[i];
  for (const j of A) for (const g of P.slice(0,6)) if (colors[g[j]]<0) {
    colors[g[j]]=col; A.push(g[j]);
  }
  assert(A.every(j=>perp[j]===perp[i]));
  records.push([i,A.length,Number(perp[i]),common]);
}
assert(P.slice(0,6).every(g=>g[0]===0));
assert.deepEqual(records,[[0,1,0,70623],[1,58653,1,40662],
  [10,52136,0,40545],[14,5586,1,40830],[30,6384,1,40830]]);
console.log('Projective suborbits, perpendicularity, common counts',records);
const C1=colorsFrom(1,range(size));
const U=range(size).filter(i=>colors[i]===3 && C1[i]===3);
assert.equal(U.length,1170);
const W=U.map(i=>colorsFrom(i,U));
const histogram=row=>{
  const h=[0,0,0,0];
  for (const j of row) h[j]++;
  return h;
};
function classes(values) {
  const m=new Map();
  values.forEach((v,i)=>{
    if (!m.has(v)) m.set(v,[]);
    m.get(v).push(i);
  });
  return Array.from(m.values());
}
const c=U.indexOf(686);
assert.deepEqual(histogram(W[c]),[1,549,512,108]);
const labels=W.map(r=>histogram(r).join(','));
const A=classes(labels);
assert.equal(A.length,21);
assert.equal(A.find(a=>a.includes(c)).length,128);
const B=classes(labels.map((s,i)=>s+','+W[c][i]));
assert.equal(B.length,62);
const signatures=W.map(r=>B.map(b=>histogram(b.map(j=>r[j])).join(',')).join('.'));
assert.equal(new Set(signatures).size,1170);

const seen=new Set([0]);
for (const i of seen) for (let j=0;j<U.length;j++) if (W[i][j]===2) seen.add(j);
assert.equal(seen.size,1170);
const basis=[];
let r=0;
for (const i of U) {
  const y=V[i].slice();
  for (let j=0;j<n;j++) if (y[j]) {
    if (!basis[j]) { basis[j]=normalized(y); r++; break; }
    const a=2*y[j];
    for (let k=j;k<n;k++) y[k]=(y[k]+a*basis[j][k])%3;
  }
}
assert.equal(r,152);
for (const mask of [1,2,3]) {
  const x=V[206].slice();
  for (let j=0;j<2;j++) if (mask>>j&1) {
    const y=act(F,V[j]), a=dot(y,x)*dot(y,V[j])%3;
    assert.equal(dot(y,V[j]),2);
    for (let k=0;k<n;k++) x[k]=(x[k]+a*V[j][k])%3;
  }
  assert(!map.has(key(normalized(x))));
}
console.log('Refinement',U.length,A.length,B.length,new Set(signatures).size,
  'rank',r,'three sign tests passed');

const Hgens=Array.from('acdfg',word), H=new Map([[key(id),id]]);
for (const x of H.values()) for (const g of Hgens) {
  const y=mul(x,g);
  H.set(key(y),y);
  assert(H.size<=256);
}
assert.equal(H.size,256);
const com=(x,y)=>eq(mul(x,y),mul(y,x));
const Z=Array.from(H.values()).filter(x=>Hgens.every(g=>com(x,g)));
assert.equal(Z.length,4);
assert(['','a','f','af'].every(w=>Z.some(x=>eq(x,word(w)))));
assert(!eq(word('af'),id) && eq(pow(word('cd'),4),word('af')));
const z=pow(word('edcbafbcdeaf'),7);
for (const [s,X,Y,m] of [
  ['a',word('cdca'),word('dede'),7],
  ['f',word('gcgf'),word('abab'),5],
  ['af',word('dgcdc'),pow(mul(word('ac'),z),2),5]
]) {
  assert(com(word(s),X) && com(word(s),Y));
  for (const [x,t] of [[X,2],[Y,3],[mul(X,Y),m]])
    assert(!eq(x,id) && eq(pow(x,t),id));
}
console.log('Subgroup',H.size,'centre',Z.length,'orders (2,3,7), (2,3,5), (2,3,5)');

// Read-only outputs for the further automorphism check in StrongSporadic.
export {P,PP,size,parent,edge,U,c,W,histogram,classes,colors};
