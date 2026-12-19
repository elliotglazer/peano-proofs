// Further finite comparisons in StrongSporadic.md, index 14. All words
// below are successive operations on the 122760 projective lines.
import assert from 'node:assert/strict';
import {P,PP,size as n,U,c,W,histogram,colors} from './onan.mjs';

const base=[0,1,686], alphabet='abcdefgG', G=[...P,PP[6]];
const parse=s=>Array.from(s,x=>{const k=alphabet.indexOf(x);assert(k>=0);return k});
const invword=w=>w.slice().reverse().map(i=>i<6?i:13-i);
const id=Uint32Array.from({length:n},(_,i)=>i);
function inverse(x) {
  const z=new Uint32Array(n);
  for(let i=0;i<n;i++) z[x[i]]=i;
  return z;
}
function mult(x,y) {
  const z=new Uint32Array(n);
  for(let i=0;i<n;i++) z[i]=y[x[i]];
  return z;
}
const perm=(w,F=G)=>w.reduce((x,j)=>mult(x,F[j]),id);
const act=(w,x,F=G)=>{for(const j of w)x=F[j][x];return x};
const tag=(x,y,z)=>(x*n+y)*n+z;
const key=w=>tag(act(w,0),act(w,1),act(w,686));
const unity=key([]);
assert(n===122760 && n**3<Number.MAX_SAFE_INTEGER && U[c]===686);
for(let j=0;j<6;j++)assert.deepEqual(P[j],PP[j]);
function hasPower(x,k) {
  return base.every(i=>{let j=i;for(let h=0;h<k;h++)j=x[j];return i===j});
}
function orbit(i,F) {
  const prev=new Int32Array(n).fill(-1), edge=new Int32Array(n);
  prev[i]=i;
  const list=[i];
  for(const j of list)for(let h=0;h<F.length;h++) {
    const y=F[h][j];
    if(prev[y]<0){prev[y]=j;edge[y]=h;list.push(y)}
  }
  function word(y) {
    assert(prev[y]>=0);
    const a=[];while(y!==i){a.push(edge[y]);y=prev[y]}
    return a.reverse();
  }
  return {list,word};
}

// The 64 lower and upper bounds in the ordered pair stabilizer.
{
  const words=['a','f','dcdc','bcdcbadcdedcdbcdedcdabcdcb'];
  const F=words.map(w=>perm(parse(w)));
  assert(F.every(x=>x[0]===0&&x[1]===1));
  assert.equal(orbit(686,F).list.length,64);
  const split=colors.slice(), B=orbit(14,P.slice(0,6));
  assert.equal(B.list.length,5586);
  for(const i of B.list)split[i]=4;
  assert.equal(PP[6][1],0);
  const cell=U.filter((v,i)=>histogram(W[i]).join()==='1,549,512,108');
  assert.equal(cell.length,128);
  const type=i=>[split[i],split[PP[6][i]]].join();
  assert.equal(type(686),'3,4');
  assert.equal(cell.filter(i=>type(i)===type(686)).length,64);
  console.log('pair stabilizer lower and upper',64,64,'order',n*58653*64);
}

// A generating pair with first element of order 31.
const X=perm(parse('cdcbgfbe'));
const h=parse('cfabagddecdbbaegabacdbe');
const Y=perm(invword(h).concat(0,h));
assert(hasPower(X,31)&&!hasPower(X,1)&&hasPower(Y,2)&&!hasPower(Y,1));
const X2=mult(X,X), X4=mult(X2,X2), X5=mult(X4,X);
for(const z of [X,X4,X5])assert(hasPower(mult(z,Y),4));
{
  let F=[X,Y];
  const data=[
    [[29,1],[140,1],[145,1],[203,0]],
    [[294,2],[352,0],[431,2],[435,1],[559,3],[679,2],[768,1]]
  ];
  for(let s=0;s<2;s++) {
    const L=orbit(base[s],F);
    assert.equal(L.list.length,[n,58653][s]);
    const next=data[s].map(([i,j])=>{
      const p=L.list[i],q=F[j][p];
      return mult(perm(L.word(p).concat(j),F),inverse(perm(L.word(q),F)));
    });
    assert(next.every(x=>base.slice(0,s+1).every(i=>x[i]===i)));
    F=next;
  }
  assert.equal(orbit(686,F).list.length,64);
  console.log('generator orbit factors',n,58653,64);
}

// Class of a, indexed by the three base images. A half-loaded hash table
// with full comparisons. The hash chooses the starting slot only.
const cap=2857239,mask=(1<<23)-1;
const keys=new Float64Array(cap),prev=new Int32Array(cap),letter=new Int8Array(cap);
const cells=new Int32Array(mask+1).fill(-1);
let count=0;
function add(x,k,g) {
  let i=(Math.imul(x,123456791)+Math.imul(Math.floor(x/4294967296),2654435761))&mask;
  while(cells[i]>=0) {
    if(keys[cells[i]]===x)return cells[i];
    i=(i+1)&mask;
  }
  assert(count<cap && k!==-2);
  prev[count]=k;letter[count]=g;
  keys[count]=x;cells[i]=count;
  return count++;
}
const known=x=>add(x,-2,0)>=0;
const inputs=[];
const back=P.map((g,j)=>base.map(i=>{
  const u=PP[j][i];let k=inputs.indexOf(u);
  if(k<0){k=inputs.length;inputs.push(u)}
  return k;
}));
const values=new Int32Array(inputs.length);
const buf=new Int8Array(49);
let length=0;
function build(k) {
  let m=0;
  while(k>0) {
    assert(m<24);
    buf[m++]=letter[k];
    k=prev[k];
  }
  for(let i=0;i<m;i++){
    const j=buf[i];
    buf[2*m-i]=j;
    buf[i]=j<6?j:13-j;
  }
  buf[m]=0;
  length=2*m+1;
}
function y(x){for(let i=0;i<length;i++)x=G[buf[i]][x];return x}
function fourth(p) {
  for(let i=0;i<3;i++){
    const x=base[i];if(y(p[y(p[y(p[y(p[x])])])])!==x)return false;
  }
  return true;
}
const hits=[0,0,0];
add(key([0]),-1,-1);
for(let k=0;k<count;k++){
  build(k);
  assert.equal(tag(y(0),y(1),y(686)),keys[k]);
  if(fourth(X)){
    hits[0]++;
    if(fourth(X4)){hits[1]++;if(fourth(X5))hits[2]++}
  }
  values.set(inputs);
  for(let i=0;i<length;i++){
    const p=G[buf[i]];
    for(let j=0;j<inputs.length;j++)values[j]=p[values[j]];
  }
  for(let i=0;i<7;i++) {
    const p=P[i],r=back[i];
    const z=tag(p[values[r[0]]],p[values[r[1]]],p[values[r[2]]]);
    add(z,k,i);
  }
}
assert.equal(count,cap);
assert.deepEqual(hits,[11191,124,31]);
console.log('involution class',count,'passing successive tests',hits);

const inversePair=parse('bacbdcbgedcb');
const v=perm([0,...invword(inversePair),0,...inversePair]);
assert(hasPower(v,19)&&!hasPower(v,1));
function subgroup(words,limit) {
  const generators=words.map(w=>perm(w)), M=new Map([[unity,[]]]);
  for(const [z,w] of M)for(let i=0;i<generators.length;i++){
    const g=generators[i], a=Math.floor(z/n),x=Math.floor(a/n);
    const t=tag(g[x],g[a%n],g[z%n]);
    if(!M.has(t)){assert(M.size<limit);M.set(t,w.concat(i))}
  }
  assert.equal(M.size,limit);
  return M;
}
const letters=s=>parse(s).map(i=>[i]);
const cols=letters('acdfg').concat([parse('bcabGdcGdbcabedcdcedcgdegdebacbdgcdgbacb')]);
const S=subgroup(cols,512);
let total=0;
for(const [z,a] of S){
  const w=a.flatMap(i=>cols[i]);
  assert.equal(key(w),z);
  if(z===unity||key(w.concat(w))!==unity)continue;
  assert(known(z));total++;
}
assert.equal(total,87);
assert.equal(key(parse('cd'.repeat(8))),unity);
assert.notEqual(key(parse('cd'.repeat(4))),unity);
assert.equal(subgroup(letters('cd'),16).size,16);
console.log('Sylow involutions',total,'single class, order-19 product');

// Odd-core check for the centralizer, independent of displacement.
const cg=letters('acdeg'), C=subgroup(cg,161280);
assert(cg.every(w=>key([0,...w])===key([...w,0])));
assert.equal(count*C.size,n*58653*64);
const seen=new Set(),short=[];
for(const [z,b] of C) {
  if(seen.has(z))continue;
  const word=b.flatMap(i=>cg[i]), cl=new Map([[z,word]]);
  for(const w of cl.values())for(const u of cg) {
    const a=invword(u).concat(w,u),p=key(a);
    assert(C.has(p));
    if(!cl.has(p))cl.set(p,a);
  }
  for(const k of cl.keys()){assert(!seen.has(k));seen.add(k)}
  if(cl.size<630){
    const q=perm(word);
    assert(hasPower(q,4));
    short.push([cl.size,hasPower(q,1)?1:hasPower(q,2)?2:4]);
  }
}
assert.deepEqual(short,[[1,1],[1,2],[2,4]]);
assert.equal(seen.size,C.size);
console.log('centralizer',C.size,'classes below 630 (length, order)',short);
