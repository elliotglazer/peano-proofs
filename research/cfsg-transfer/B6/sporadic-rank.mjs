// Numerical checks for SporadicRank.md using the literal v2 presentation words.
import {readFileSync} from 'node:fs';
import assert from 'node:assert/strict';
const json=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const {groups}=json('./rank-data.json');
const rows=json('../Shared/catalogue_data/words.json').rows;
const words=name=>{
  const row=rows.find(r=>r.name===name);
  assert(row);
  return row.words.map(w=>w.map(i=>String.fromCharCode((i%2?65:97)+(i>>1))).join(''));
};
const range=n=>Array.from({length:n},(_,i)=>i);
const char=(i,inv=false)=>String.fromCharCode((inv?65:97)+i);
const inverse=w=>[...w].reverse().map(c=>c===c.toLowerCase()?c.toUpperCase():c.toLowerCase()).join('');
function diagram(name,edges,pairs){
  const f=words(name),A=[...new Set(edges.join(''))];
  assert.equal(A.length,rows.find(r=>r.name===name).generators);
  const linked=(s,t)=>edges.includes(s+t)||edges.includes(t+s);
  for(const a of A){
    assert(f.includes(a+a));
    for(const b of A)if(a<b){
      assert(f.includes((a+b).repeat(linked(a,b)?3:2)));
      if(linked(a,b))assert(A.every(c=>!linked(c,a)||!linked(c,b)));
    }
  }
  const seen=new Set([A[0]]);
  for(const x of seen)for(const y of A)if(linked(x,y))seen.add(y);
  assert.equal(seen.size,A.length);
  for(const s of pairs){
    assert(edges.includes(s));
    for(const t of pairs)if(s!==t)for(const a of s)for(const b of t)assert(a!==b&&!linked(a,b));
  }
  console.log(name,'connected triangle-free diagram, isolated pairs',pairs);
}
diagram('M',['ab','bc','cd','de','af','fg','gh','hi','aj','jk','kl'],['cd','gh','kl']);
diagram('B',['ab','bc','cd','de','ef','fg','gh','ei','ij','jk'],['ab','gh','jk']);
diagram('Fi23',['ab','bc','cd','de','ef','fg','gj','dh','hi'],['ab','fg','hi']);
{
  const f=words('Fi24Prime');
  const E=['bc','cd','de','ef','fi','cg','gh'];
  const A='bcdefghi';
  for(const s of A+'k')assert(f.includes(s+s));
  for(const s of A)for(const t of A)if(s<t)assert(f.includes((s+t.toUpperCase()).repeat(E.includes(s+t)?3:2)));
  for(const w of ['aaa','jjj','aBaBaB','jKjKjK','bJbJ',...'cdegh'.split('').map(s=>('a'+s.toUpperCase()).repeat(2))])assert(f.includes(w));
  console.log('Fi24Prime subdiagram, odd end letters and inversions');
}
export function linear(cert) {
  const {p,n,out}=cert,nb=Math.ceil(Math.log2(p));
  assert([2,3,5,7,11].includes(p)&&n>=1&&n<=154);
  const id=new Uint8Array(n*n);for(const i of range(n))id[i*n+i]=1;
  const matrix=t=>{
    const b=Buffer.from(t,'base64');assert.equal(b.toString('base64'),t);
    assert.equal(b.length,Math.ceil(n*n*nb/8));
    const X=new Uint8Array(n*n);
    for(let k=0;k<b.length*8;k++)if(b[k>>3]&(1<<(k&7))){
      assert(k<n*n*nb);X[Math.floor(k/nb)]|=1<<(k%nb);
    }
    assert(X.every(x=>x<p));return X;
  };
  const gens=out.map(matrix);
  const eq=(A,B)=>A.every((x,j)=>x===B[j]);
  function mul(A,B){
    const R=new Uint8Array(n*n),t=new Uint32Array(n);
    for(let i=0;i<n*n;i+=n){
      t.fill(0);
      for(let j=0;j<n;j++){
        const a=A[i+j];if(a)for(let k=0;k<n;k++)t[k]+=a*B[n*j+k];
      }
      for(let j=0;j<n;j++)R[i+j]=t[j]%p;
    }
    return R;
  }
  const pow=(x,k)=>{
    assert(Number.isSafeInteger(k)&&k>=0&&k<65536);
    let y=id;
    while(k){if(k&1)y=mul(y,x);k>>=1;if(k)x=mul(x,x);}
    return y;
  };
  function inv(A){
    let X=id;
    for(let j=0;j<256;j++){
      const Y=mul(X,A);
      if(eq(Y,id)){assert(eq(mul(A,X),id));return X;}
      X=Y;
    }
    throw Error('order bound exceeded');
  }
  const map=new Map();
  gens.forEach((x,j)=>{map.set(char(j),x);map.set(char(j,true),inv(x));});
  const word=s=>[...s].reduce((x,c)=>{assert(map.has(c));return mul(x,map.get(c));},id);
  const commute=(x,y)=>eq(mul(x,y),mul(y,x));
  return {id,gens,word,pow,inv,mul,eq,commute};
}
function check(name,d){
  const c=name==='J3'?json('../B5/eights.json').J3:d;
  const {id,word,pow,mul,eq,commute,gens}=linear(c);
  assert.equal(gens.length,rows.find(r=>r.name===name).generators);
  for(const w of words(name))assert(eq(word(w),id),name+' '+w);
  const reg=(d.recovery??['a','b']).map(word);
  for(const [i,j] of d.instructions){
    assert(reg[j]);if(i>=0)assert(reg[i]);
    reg.push(i<0?pow(reg[j],-i):mul(reg[i],reg[j]));
  }
  const Y=d.result.map(i=>reg[i]);
  if(name==='J3'){
    const [x,y,h,t]=Y;
    assert(eq(mul(h,x),mul(mul(pow(x,2),y),h)));
    assert(eq(mul(h,y),mul(x,h)));
    assert(commute(pow(h,4),t));
    Y.splice(2,1);
  }
  let G=[id];
  for(const x of Y){
    assert(eq(pow(x,3),id)&&Y.every(y=>commute(x,y)));
    const T=G.map(y=>mul(y,x));G=G.concat(T,T.map(y=>mul(y,x)));
  }
  assert.equal(G.length,name==='J3'?27:81);
  const distinct=new Set(G.map(X=>Buffer.from(X).toString('base64')));
  assert.equal(distinct.size,G.length);
  console.log(name,'dimension',c.n,'relators',words(name).length,'elementary order',G.length);
}
for(const [name,d] of Object.entries(groups))check(name,d);
const shared=json('../B7/data/sporadic.json');
for(const k of ['Th','Co2'])assert.deepEqual(rows.find(r=>r.name===k).words,shared[k].words);
await import('../B7/sporadic.mjs');
